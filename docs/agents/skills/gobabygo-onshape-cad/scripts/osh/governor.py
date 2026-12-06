#!/usr/bin/env python3
"""Onshape REST governor: one shared rate limiter, STOP flag, regen mutex and push gate for every lane, agent and tab.

Why (2026-11-28/29): regen polling of /features + /parts, two overlapping full Part Studio regens (PS1 + a scratch copy -> ~2 h of
500/503 that scripts retried) and repeated assembly reads gave an ACCOUNT-WIDE 429 (Retry-After ~18 h, extended by the retries).
Under that 429 the Onshape web UI can't regenerate a Part Studio either.

State lives in files, so every loopback server (one per lane, any port) and this CLI share it under an flock:
  $GBG_GOV_DIR (default <cache>/gbg-onshape)/state.json      buckets, STOP, regen lock, per-lane counters
                                              /calls.jsonl     one line per call / refusal / STOP / lock event
                                              /manifest.json   sha256 -> {mcp, scratch, revert} records (the push gate)
                                              /config.json     optional overrides of DEFAULTS (see `config`)
The page talks to it through loopback.py: POST /gov/<op> with a JSON body (helpers.js gfetch). If the page can't reach it, gfetch
refuses (fail closed).

CLI (owner / lead / lanes):
  governor.py status [--lane L] [--json]        STOP, lock, buckets, per-lane counters; --lane prints the STATE.md line
  governor.py clear --as owner|lead --reason R  clear STOP by hand (owner/lead only; the 429 policy says WAIT it out)
  governor.py budget <lane> <n>                 set one lane's REST budget (default lane_budget)
  governor.py record mcp <fs> --bundle <t.fs> --lane L [--note N]     after mcp test_feature PASSED on a bundle composed from <fs>
  governor.py record scratch <fs> --verdict 'OK ...' --lane L         manual fallback (postPush records it by itself)
  governor.py gate <fs> fs1|scratch             would pushFS accept these bytes? (exit 0 yes / 1 no)
  governor.py lock <lane> <element> <op> / unlock <lane>   regen mutex for out-of-page regens (e.g. MCP put_featurescript)
  governor.py log [--tail N]                    the last N calls.jsonl lines
  governor.py config [key=json ...]             show / set config.json overrides
"""
import email.utils, fcntl, hashlib, json, os, sys, time, uuid

DIR = os.path.expanduser(os.environ.get('GBG_GOV_DIR', '~/.cache/gbg-onshape'))
TEST_CLOCK = os.environ.get('GBG_GOV_TEST_CLOCK') == '1'      # self-test only: take `now` from the request body (fake clock)

DEFAULTS = {
    'per_min': 6,                 # at most this many REST calls in any 60 s, all lanes together
    'per_hour': 60,               # ... and in any 3600 s
    'class_per_hour': {'featurescript': 4, 'features.get': 8},   # the 429-prone endpoints (429 after ~6 calls seen)
    'lane_budget': 60,            # default REST calls per lane (lane_budgets overrides per lane)
    'lane_budgets': {},
    'stop_429_margin_s': 900,     # STOP = Retry-After + this margin
    'stop_429_default_s': 7200,   # a 429 without a readable Retry-After
    'stop_5xx_s': 1800,           # any 500/502/503/504: 30 min STOP (the regen is still running or the server is sick)
    'regen_lock_timeout_s': 2700, # a regen lock nobody released expires after this
    'regen_expected_s': {'1c89007ad952836e45a389e2': 600, '7b16bad691ee16741c16ac96': 600, 'default': 300},  # PS1 / FS1 600, scratch 300
    'settle_max_checks': 5,
}
STOP_STATUSES = (500, 502, 503, 504)


def _p(n): return os.path.join(DIR, n)


def cfg():
    c = json.loads(json.dumps(DEFAULTS))
    try:
        c.update(json.load(open(_p('config.json'))))
    except FileNotFoundError:
        pass
    return c


class Locked:
    """flock on state.lock; read state.json + manifest.json, write them back atomically on exit."""
    def __enter__(self):
        os.makedirs(DIR, exist_ok=True)
        self.fd = open(_p('state.lock'), 'a+')
        fcntl.flock(self.fd, fcntl.LOCK_EX)
        self.st = self._load('state.json', {'stop': None, 'recent': [], 'lanes': {}, 'lock': None, 'pending': {}})
        self.mf = self._load('manifest.json', {})
        self.st0, self.mf0 = json.dumps(self.st, sort_keys=True), json.dumps(self.mf, sort_keys=True)
        return self

    def _load(self, n, dflt):
        try:
            return json.load(open(_p(n)))
        except FileNotFoundError:
            return dflt

    def _save(self, n, obj):
        tmp = _p(n + '.tmp')
        with open(tmp, 'w') as f:
            json.dump(obj, f, indent=1, sort_keys=True)
        os.replace(tmp, _p(n))

    def __exit__(self, *exc):
        if json.dumps(self.st, sort_keys=True) != self.st0:
            self._save('state.json', self.st)
        if json.dumps(self.mf, sort_keys=True) != self.mf0:
            self._save('manifest.json', self.mf)
        fcntl.flock(self.fd, fcntl.LOCK_UN)
        self.fd.close()


def log(ev):
    os.makedirs(DIR, exist_ok=True)
    with open(_p('calls.jsonl'), 'a') as f:
        f.write(json.dumps(ev, sort_keys=True) + '\n')


def hm(t): return time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(t))


def _lane(st, lane):
    return st['lanes'].setdefault(lane, {'used': 0, 'refused': 0, 'status': {}, 'cls': {}, 'ms': 0, 'first': None, 'last': None})


def _stop_active(st, now):
    s = st.get('stop')
    if s and now >= s['until']:
        log({'t': now, 'ev': 'stop_expired', 'stop': s})
        st['stop'] = None
        return None
    return s


def _set_stop(st, now, until, reason, status, lane):
    s = st.get('stop')
    if s and s['until'] >= until:          # never shorten a longer STOP
        return s
    st['stop'] = {'until': until, 'reason': reason, 'status': status, 'lane': lane, 'set_at': now}
    log({'t': now, 'ev': 'stop_set', 'stop': st['stop']})
    return st['stop']


def retry_after_s(ra, now):
    if ra in (None, ''):
        return None
    try:
        return max(0.0, float(ra))
    except ValueError:
        try:
            return max(0.0, email.utils.parsedate_to_datetime(ra).timestamp() - now)
        except Exception:
            return None


def lock_info(lk, now):
    return None if not lk else dict(lk, expires_in_s=round(lk['expires'] - now))


# ---------------------------------------------------------------- operations (each returns a JSON-able dict)
def op_acquire(b, now):
    c = cfg(); lane = b.get('lane') or ''; cls = b.get('cls') or 'other'
    with Locked() as L:
        st = L.st

        def refuse(reason, why, **kw):
            if lane:
                _lane(st, lane)['refused'] += 1
            log({'t': now, 'ev': 'refused', 'lane': lane, 'method': b.get('method'), 'cls': cls, 'reason': reason, 'why': why})
            return dict(ok=False, reason=reason, why=why, **kw)

        if not lane:
            return refuse('no_lane', 'window.LANE is not set: set it (e.g. "l48") before loading helpers.js')
        s = _stop_active(st, now)
        if s:
            return refuse('stop', 'STOP until %s (%s); no Onshape calls, no retries. Status: governor.py status' % (hm(s['until']), s['reason']), stop=s)
        ln = _lane(st, lane)
        budget = c['lane_budgets'].get(lane, c['lane_budget'])
        if ln['used'] >= budget:
            return refuse('budget', 'lane %s used its REST budget %d/%d (lead: governor.py budget %s <n>)' % (lane, ln['used'], budget, lane), used=ln['used'], budget=budget)
        st['recent'] = [r for r in st['recent'] if r[0] > now - 3600]
        rec = st['recent']
        m = [r[0] for r in rec if r[0] > now - 60]
        if len(m) >= c['per_min']:
            w = min(m) + 60 - now
            return dict(ok=False, reason='throttle', wait_s=round(w + 0.5, 1), why='%d calls in the last 60 s (max %d)' % (len(m), c['per_min']))
        if len(rec) >= c['per_hour']:
            w = min(r[0] for r in rec) + 3600 - now
            return dict(ok=False, reason='throttle', wait_s=round(w + 0.5, 1), why='%d calls in the last hour (max %d)' % (len(rec), c['per_hour']))
        cap = c['class_per_hour'].get(cls)
        if cap is not None:
            k = [r[0] for r in rec if r[2] == cls]
            if len(k) >= cap:
                w = min(k) + 3600 - now
                return dict(ok=False, reason='throttle', wait_s=round(w + 0.5, 1), why='%d %s calls in the last hour (max %d)' % (len(k), cls, cap))
        cid = uuid.uuid4().hex[:12]
        rec.append([now, lane, cls])
        st['pending'] = {k: v for k, v in st['pending'].items() if v['t'] > now - 7200}
        st['pending'][cid] = {'t': now, 'lane': lane, 'cls': cls, 'method': b.get('method')}
        ln['used'] += 1; ln['cls'][cls] = ln['cls'].get(cls, 0) + 1
        ln['first'] = ln['first'] or now; ln['last'] = now
        return dict(ok=True, id=cid, used=ln['used'], budget=budget)


def op_report(b, now):
    c = cfg(); lane = b.get('lane') or ''; status = int(b.get('status') or 0)
    with Locked() as L:
        st = L.st
        st['pending'].pop(b.get('id'), None)
        ln = _lane(st, lane)
        ln['status'][str(status)] = ln['status'].get(str(status), 0) + 1
        ln['ms'] += int(b.get('ms') or 0)
        log({'t': now, 'ev': 'call', 'lane': lane, 'method': b.get('method'), 'cls': b.get('cls'), 'path': b.get('path'),
             'status': status, 'ms': int(b.get('ms') or 0), 'retry_after': b.get('retry_after')})
        stop = None
        if status == 429:
            ra = retry_after_s(b.get('retry_after'), now)
            dur = (ra + c['stop_429_margin_s']) if ra is not None else c['stop_429_default_s']
            stop = _set_stop(st, now, now + dur, '429 on %s %s, Retry-After %s' % (b.get('method'), b.get('cls'), b.get('retry_after')), status, lane)
        elif status in STOP_STATUSES:
            stop = _set_stop(st, now, now + c['stop_5xx_s'], '%d on %s %s' % (status, b.get('method'), b.get('cls')), status, lane)
        return dict(ok=True, stop=stop)


def op_lock(b, now):
    c = cfg(); el = b.get('el') or ''; holder = b.get('holder') or ''
    exp = c['regen_expected_s'].get(el, c['regen_expected_s']['default'])
    with Locked() as L:
        st = L.st; lk = st.get('lock')
        if lk and now >= lk['expires']:
            log({'t': now, 'ev': 'lock_expired', 'lock': lk}); lk = st['lock'] = None
        if lk and lk['holder'] != holder:
            log({'t': now, 'ev': 'lock_refused', 'lane': b.get('lane'), 'el': el, 'op': b.get('op'), 'held_by': lk})
            return dict(ok=False, why='a regen is in flight: lane %s, %s on %s since %s (expires in %d s). One Part Studio regen at a time.'
                        % (lk['lane'], lk['op'], lk['el'], hm(lk['t']), lk['expires'] - now), lock=lock_info(lk, now))
        new = {'holder': holder, 'lane': b.get('lane'), 'el': el, 'op': b.get('op'), 't': lk['t'] if lk else now,
               'expires': now + c['regen_lock_timeout_s']}
        st['lock'] = new
        log({'t': now, 'ev': 'lock' if not lk else 'lock_reenter', 'lock': new})
        return dict(ok=True, expected_s=exp, lock=lock_info(new, now))


def op_unlock(b, now):
    with Locked() as L:
        st = L.st; lk = st.get('lock')
        if not lk or lk['holder'] != b.get('holder'):
            return dict(ok=False, why='not held by this page', lock=lock_info(lk, now))
        st['lock'] = None
        log({'t': now, 'ev': 'unlock', 'lane': b.get('lane'), 'el': lk['el'], 'held_s': round(now - lk['t']), 'verdict': b.get('verdict')})
        return dict(ok=True)


def op_expected(b, now):
    c = cfg()
    return dict(ok=True, expected_s=c['regen_expected_s'].get(b.get('el') or '', c['regen_expected_s']['default']),
                max_checks=c['settle_max_checks'])


def sha_file(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def gate_check(mf, h, role):
    r = mf.get(h) or {}
    if r.get('revert'):
        return True, 'revert: these bytes were live in FS1 before push %s' % r['revert'].get('name')
    miss = []
    if not r.get('mcp'):
        miss.append('no MCP test_feature pass recorded (governor.py record mcp <fs> --bundle <t.fs> --lane L)')
    if role == 'fs1' and not r.get('scratch'):
        miss.append('no scratch build pass recorded for these bytes (push to the scratch FS + settle + postPush OK first)')
    return (not miss), '; '.join(miss) or 'mcp%s recorded' % (' + scratch' if role == 'fs1' else '')


def op_gate(b, now, serve_dir):
    """b: name (file in the serve dir), hash (sha256 of the text the page will push), role fs1|scratch."""
    p = os.path.join(serve_dir, os.path.basename(b.get('name') or ''))
    if not os.path.isfile(p):
        return dict(ok=False, why='no file %s in the serve dir' % b.get('name'))
    fh = sha_file(p)
    if fh != b.get('hash'):
        return dict(ok=False, why='the page text hash %s != the served file hash %s (BOM / encoding?): refused' % (str(b.get('hash'))[:12], fh[:12]))
    with Locked() as L:
        ok, why = gate_check(L.mf, fh, b.get('role'))
    log({'t': now, 'ev': 'gate', 'lane': b.get('lane'), 'name': b.get('name'), 'hash': fh[:16], 'role': b.get('role'), 'ok': ok, 'why': why})
    return dict(ok=ok, why=why, hash=fh)


def record(kind, h, info, now):
    with Locked() as L:
        L.mf.setdefault(h, {})[kind] = dict(info, t=now)
    log({'t': now, 'ev': 'record', 'kind': kind, 'hash': h[:16], 'info': info})


def op_record(b, now):
    kind = b.get('kind'); h = b.get('hash') or ''
    if len(h) != 64:
        return dict(ok=False, why='bad hash')
    if kind == 'scratch':
        if not str(b.get('verdict', '')).startswith('OK'):
            return dict(ok=False, why='scratch record needs a postPush verdict starting OK')
        record('scratch', h, {'lane': b.get('lane'), 'verdict': str(b.get('verdict'))[:300], 'name': b.get('name')}, now)
    elif kind == 'revert':
        record('revert', h, {'lane': b.get('lane'), 'name': b.get('name')}, now)
    else:
        return dict(ok=False, why='the page may record only scratch / revert (mcp is recorded by the CLI)')
    return dict(ok=True)


def op_status(b, now):
    c = cfg()
    with Locked() as L:
        st = L.st
        s = _stop_active(st, now)
        lk = st.get('lock')
        if lk and now >= lk['expires']:
            lk = None
        rec = [r for r in st['recent'] if r[0] > now - 3600]
        return dict(ok=True, now=now, stop=s, lock=lock_info(lk, now), last_min=sum(1 for r in rec if r[0] > now - 60),
                    last_hour=len(rec), per_min=c['per_min'], per_hour=c['per_hour'], lanes=st['lanes'],
                    budgets={k: c['lane_budgets'].get(k, c['lane_budget']) for k in st['lanes']})


def handle(op, body, serve_dir):
    """Called by loopback.py for POST /gov/<op>. Returns (http status, dict)."""
    now = float(body['now']) if TEST_CLOCK and body.get('now') is not None else time.time()
    ops = {'acquire': op_acquire, 'report': op_report, 'lock': op_lock, 'unlock': op_unlock, 'expected': op_expected,
           'record': op_record, 'status': op_status}
    if op == 'gate':
        return 200, op_gate(body, now, serve_dir)
    if op not in ops:
        return 404, {'ok': False, 'why': 'unknown op ' + op}
    return 200, ops[op](body, now)


# ---------------------------------------------------------------- CLI
def lane_line(d, lane):
    ln = d['lanes'].get(lane)
    if not ln:
        return 'REST (governor): lane %s used 0/%s; global %d/min %d/h; STOP %s' % (
            lane, d['budgets'].get(lane, cfg()['lane_budget']), d['last_min'], d['last_hour'], 'none' if not d['stop'] else 'until ' + hm(d['stop']['until']))
    stx = ' '.join('%s:%d' % kv for kv in sorted(ln['status'].items()))
    return 'REST (governor): lane %s used %d/%d (status %s; refused %d; %.0f s in calls); global last hour %d/%d; STOP %s' % (
        lane, ln['used'], d['budgets'][lane], stx or '-', ln['refused'], ln['ms'] / 1000, d['last_hour'], d['per_hour'],
        'none' if not d['stop'] else 'until %s (%s)' % (hm(d['stop']['until']), d['stop']['reason']))


def main(a):
    now = time.time()
    if not a or a[0] in ('-h', '--help'):
        print(__doc__); return 0
    cmd = a[0]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if cmd == 'status':
        d = op_status({}, now)
        if '--json' in a:
            print(json.dumps(d, indent=1)); return 0
        if opt('--lane'):
            print(lane_line(d, opt('--lane'))); return 0
        s = d['stop']
        print('STOP: ' + ('NONE' if not s else 'SET until %s (in %.1f h): %s [lane %s]' % (hm(s['until']), (s['until'] - now) / 3600, s['reason'], s['lane'])))
        lk = d['lock']
        print('regen lock: ' + ('free' if not lk else 'HELD by lane %s: %s on %s since %s, expires in %d s' % (lk['lane'], lk['op'], lk['el'], hm(lk['t']), lk['expires_in_s'])))
        print('bucket: %d in the last 60 s (max %d), %d in the last hour (max %d)' % (d['last_min'], d['per_min'], d['last_hour'], d['per_hour']))
        for k in sorted(d['lanes']):
            print('  ' + lane_line(d, k).split(': ', 1)[1].split('; global')[0])
        print('dir: ' + DIR)
        return 1 if s else 0
    if cmd == 'clear':
        who = opt('--as'); why = opt('--reason')
        if who not in ('owner', 'lead') or not why:
            print('refused: clear needs --as owner|lead and --reason "<why>" (a 429 STOP should be waited out)'); return 2
        with Locked() as L:
            old = L.st.get('stop'); L.st['stop'] = None
        log({'t': now, 'ev': 'stop_cleared', 'by': who, 'reason': why, 'old': old})
        print('STOP cleared by %s (%s); was: %s' % (who, why, json.dumps(old))); return 0
    if cmd == 'budget':
        c = cfg(); over = json.load(open(_p('config.json'))) if os.path.exists(_p('config.json')) else {}
        over.setdefault('lane_budgets', dict(c['lane_budgets']))[a[1]] = int(a[2])
        os.makedirs(DIR, exist_ok=True); json.dump(over, open(_p('config.json'), 'w'), indent=1)
        print('lane %s budget %d' % (a[1], int(a[2]))); return 0
    if cmd == 'config':
        over = json.load(open(_p('config.json'))) if os.path.exists(_p('config.json')) else {}
        for kv in a[1:]:
            k, v = kv.split('=', 1); over[k] = json.loads(v)
        if a[1:]:
            os.makedirs(DIR, exist_ok=True); json.dump(over, open(_p('config.json'), 'w'), indent=1)
        print(json.dumps(cfg(), indent=1)); return 0
    if cmd == 'record':
        kind, f = a[1], a[2]; h = sha_file(f); lane = opt('--lane')
        if not lane:
            print('refused: --lane L required'); return 2
        if kind == 'mcp':
            bundle = opt('--bundle')
            if not bundle or not os.path.isfile(bundle):
                print('refused: --bundle <the t.fs passed to mcp test_feature> required'); return 2
            record('mcp', h, {'lane': lane, 'bundle': sha_file(bundle), 'bundle_name': os.path.basename(bundle), 'note': opt('--note', '')}, now)
        elif kind == 'scratch':
            v = opt('--verdict', '')
            if not v.startswith('OK'):
                print('refused: --verdict must be the postPush verdict starting OK'); return 2
            record('scratch', h, {'lane': lane, 'verdict': v[:300], 'name': os.path.basename(f)}, now)
        else:
            print('kind must be mcp|scratch'); return 2
        print('recorded %s for %s sha256 %s' % (kind, f, h[:16])); return 0
    if cmd == 'gate':
        h = sha_file(a[1])
        with Locked() as L:
            ok, why = gate_check(L.mf, h, a[2])
        print(('PASS ' if ok else 'REFUSED ') + a[1] + ' ' + h[:16] + ': ' + why); return 0 if ok else 1
    if cmd == 'lock':
        d = op_lock({'lane': a[1], 'holder': 'cli:' + a[1], 'el': a[2], 'op': ' '.join(a[3:]) or 'cli'}, now)
        print(json.dumps(d)); return 0 if d['ok'] else 1
    if cmd == 'unlock':
        d = op_unlock({'lane': a[1], 'holder': 'cli:' + a[1], 'verdict': 'cli unlock'}, now)
        print(json.dumps(d)); return 0 if d['ok'] else 1
    if cmd == 'log':
        n = int(opt('--tail', '20'))
        try:
            print(''.join(open(_p('calls.jsonl')).readlines()[-n:]), end='')
        except FileNotFoundError:
            print('(no calls yet)')
        return 0
    print('unknown command ' + cmd); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
