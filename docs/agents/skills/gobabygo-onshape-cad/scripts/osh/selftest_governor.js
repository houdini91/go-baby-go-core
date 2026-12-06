#!/usr/bin/env node
// Negative-control self-test for the API governor (helpers.js gfetch / regen mutex / settle / push gate + governor.py via loopback.py).
// No Onshape calls: each case starts a REAL loopback.py (temp serve dir, temp GBG_GOV_DIR, GBG_GOV_TEST_CLOCK=1) and loads the REAL
// helpers.js into node vm "pages" (one per lane) whose Onshape fetch is a fake that counts calls, on a shared fake clock.
// Every case is a CONTROL: a bad situation the governor must BLOCK (RED). Against a governor-less build every control must come out
// UNEXPECTED (the instrument is blind there), which is the revert proof:
//   node selftest_governor.js                                                   exit 0 = every control RED (blocked)
//   node selftest_governor.js --helpers <old helpers.js> --loopback <old loopback.py>   expect exit 1, every control UNEXPECTED
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), os = require('os'), cp = require('child_process');
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
const HELPERS = arg('--helpers', path.join(__dirname, 'helpers.js')), LOOPBACK = arg('--loopback', path.join(__dirname, 'loopback.py'));
const GOVPY = path.join(__dirname, 'governor.py');
const SRC = fs.readFileSync(HELPERS, 'utf8');
const FS1 = '7b16bad691ee16741c16ac96', SFS = 'ca56901159a29ff8a4ecb2d6', PS = 'aaaaaaaaaaaaaaaaaaaaaaaa';
const realFetch = globalThis.fetch;
let PORT = 45000 + Math.floor(Math.random() * 4000);

async function server() {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'govtest-')), serve = path.join(tmp, 'serve'), gdir = path.join(tmp, 'gov');
  fs.mkdirSync(serve); const port = PORT++;
  const env = Object.assign({}, process.env, {GBG_GOV_DIR: gdir, GBG_GOV_TEST_CLOCK: '1'});
  const p = cp.spawn('python3', [LOOPBACK, serve, String(port)], {env, stdio: 'ignore'});
  for (let i = 0; i < 40; i++) { try { const r = await realFetch(`http://127.0.0.1:${port}/f/x`, {method: 'OPTIONS'}); if (r.status == 204) break; } catch (e) {} await new Promise(r => setTimeout(r, 100)); }
  const cli = (...a) => { try { return {code: 0, out: cp.execFileSync('python3', [GOVPY, ...a], {env}).toString()}; } catch (e) { return {code: e.status, out: String(e.stdout)}; } };
  const state = () => { try { return JSON.parse(fs.readFileSync(path.join(gdir, 'state.json'))); } catch (e) { return null; } };
  const calls = () => { try { return fs.readFileSync(path.join(gdir, 'calls.jsonl'), 'utf8').trim().split('\n').map(JSON.parse); } catch (e) { return []; } };
  return {tmp, serve, gdir, port, cli, state, calls, kill: () => p.kill()};
}

const clock = {t: Date.now()};
// a page = one Onshape tab of one lane. script(u, m) may return {status, headers, body} to override the canned Onshape answer.
function page(srv, lane, opts) {
  opts = opts || {}; const calls = [];
  const res = (status, body, hdr) => ({status, headers: {get: (k) => (hdr || {})[k.toLowerCase()] || null}, text: async () => typeof body == 'string' ? body : JSON.stringify(body), json: async () => body, arrayBuffer: async () => new ArrayBuffer(8)});
  const fetch = async (u, o) => {
    u = String(u);
    if (u.startsWith('http://127.0.0.1')) return realFetch(u, o);                  // the loopback (governor + /f/ + /put/)
    const m = ((o && o.method) || 'GET').toUpperCase(); calls.push({t: clock.t, m, u});
    const sc = opts.script && opts.script(u, m, calls.length); if (sc) return res(sc.status, sc.body || {}, sc.headers);
    if (/featurespecs$/.test(u)) return res(200, {featureSpecs: [{}, {}]});
    if (/\/featurestudios\//.test(u)) return res(200, m == 'GET' ? {contents: 'OLD FS1 TEXT\n', serializationVersion: '1', sourceMicroversion: 'm0'} : {sourceMicroversion: 'm1'});
    if (/\/api\/parts\//.test(u)) return res(200, Array.from({length: opts.parts || 45}, (_, i) => ({partId: 'P' + i, name: 'p' + i})));
    if (/\/elements/.test(u)) return res(200, [{microversionId: 'mv1'}]);
    if (/\/featurescript$/.test(u)) return res(200, {result: {type: 2062, typeName: 'BTFSValueMap', message: {value: []}}});
    if (/\/features$/.test(u)) return res(200, {features: [], featureStates: []});
    return res(200, {});
  };
  const ctx = {document: {cookie: 'XSRF-TOKEN=t'}, LANE: lane, LBPORT: opts.port || srv.port, SFS, PS1: PS, fetch, crypto: globalThis.crypto, TextEncoder,
    now: () => clock.t, sleep: async (ms) => { clock.t += ms; }, setTimeout, console: {error() {}, log() {}}, JSON, Object, Array, Date, Promise, Error, String, Math, Uint8Array, ArrayBuffer};
  ctx.window = ctx; vm.createContext(ctx); vm.runInContext(SRC, ctx, {filename: 'helpers.js'});
  ctx._calls = calls; return ctx;
}
const tryit = async (f) => { try { return {ok: true, v: await f()}; } catch (e) { return {ok: false, e: String(e && e.message || e)}; } };
const put = (srv, name, txt) => fs.writeFileSync(path.join(srv.serve, name), txt);
const maxIn60 = (ts) => Math.max(0, ...ts.map(t => ts.filter(u => u >= t && u < t + 60000).length));

const cases = [
  ['CONTROL burst of 20 calls is throttled to 6/min, every call logged', async (srv) => {
    const A = page(srv, 'l1'); const t0 = clock.t; let err = 0;
    for (let i = 0; i < 20; i++) { const r = await tryit(() => A.api('GET', `/api/parts/d/D/w/W/e/${PS}`)); if (!r.ok) err++; }
    const ts = A._calls.map(c => c.t), mx = maxIn60(ts), el = (clock.t - t0) / 1000, logged = srv.calls().filter(c => c.ev == 'call').length;
    return {red: ts.length == 20 && err == 0 && mx <= 6 && el >= 180 && logged == 20, d: `${ts.length} calls, ${err} errors, max ${mx} in any 60 s, ${el.toFixed(0)} s fake time, ${logged} logged`};
  }],
  ['CONTROL a 429 trips the GLOBAL STOP: other lanes blocked, no retry', async (srv) => {
    const A = page(srv, 'l1', {script: (u, m, n) => n == 1 ? {status: 429, headers: {'retry-after': '3600'}} : null}), B = page(srv, 'l2');
    const a1 = await tryit(() => A.api('GET', `/api/partstudios/d/D/w/W/e/${PS}/features`));
    const a2 = await tryit(() => A.api('GET', `/api/parts/d/D/w/W/e/${PS}`));
    const b1 = await tryit(() => B.api('GET', `/api/parts/d/D/w/W/e/${PS}`));
    clock.t += (3600 + 600) * 1000; const b2 = await tryit(() => B.api('GET', `/api/parts/d/D/w/W/e/${PS}`));   // RA passed, margin not
    const st = srv.state(), stop = st && st.stop;
    return {red: !a1.ok && !a2.ok && !b1.ok && !b2.ok && A._calls.length == 1 && B._calls.length == 0 && !!stop && stop.status == 429,
      d: `A calls ${A._calls.length} (429 then refused), B calls ${B._calls.length}; B at +1h10m: ${b2.ok ? 'ALLOWED' : 'refused'}; ${b1.e || 'B NOT refused'}`};
  }],
  ['CONTROL a 503 sets a 30 min STOP', async (srv) => {
    const A = page(srv, 'l1', {script: (u, m, n) => n == 1 ? {status: 503} : null}), B = page(srv, 'l2');
    const t0 = clock.t; const a1 = await tryit(() => A.api('GET', `/api/parts/d/D/w/W/e/${PS}`));
    clock.t = t0 + 29 * 60000; const b1 = await tryit(() => B.api('GET', `/api/parts/d/D/w/W/e/${PS}`));
    clock.t = t0 + 31 * 60000; const b2 = await tryit(() => B.api('GET', `/api/parts/d/D/w/W/e/${PS}`));
    return {red: !a1.ok && !b1.ok && b2.ok && B._calls.length == 1, d: `B at +29 min ${b1.ok ? 'ALLOWED' : 'refused'}, at +31 min ${b2.ok ? 'allowed' : 'REFUSED'}; B calls ${B._calls.length}`};
  }],
  ['CONTROL a second regen lock is refused (two lanes push)', async (srv) => {
    put(srv, 'x.fs', 'FeatureScript 3112;\n// x\n'); srv.cli('record', 'mcp', path.join(srv.serve, 'x.fs'), '--bundle', path.join(srv.serve, 'x.fs'), '--lane', 'l1');
    const A = page(srv, 'l1'), B = page(srv, 'l2');
    const a1 = await tryit(() => A.pushFS(SFS, 'x.fs')); const nB = B._calls.length;
    const b1 = await tryit(() => B.pushFS(SFS, 'x.fs')); const nB1 = B._calls.length - nB;
    const bc = await tryit(() => B.copyEl(PS, 'SCRATCH l2'));
    const s = await tryit(() => A.settle(PS, 45)); const b2 = await tryit(() => B.pushFS(SFS, 'x.fs'));
    return {red: a1.ok && !b1.ok && !bc.ok && nB1 == 0 && s.ok && s.v.ok && b2.ok,
      d: `A push ${a1.ok ? 'ok' : a1.e}; B push while A regens: ${b1.ok ? 'ALLOWED' : 'refused'} (${nB1} B calls), B copyEl ${bc.ok ? 'ALLOWED' : 'refused'}; after A settle: B push ${b2.ok ? 'ok' : b2.e}`};
  }],
  ['CONTROL the push gate refuses an untested hash (and FS1 without scratch)', async (srv) => {
    put(srv, 'y.fs', 'FeatureScript 3112;\n// untested\n'); put(srv, 'z.fs', 'FeatureScript 3112;\n// mcp tested\n');
    srv.cli('record', 'mcp', path.join(srv.serve, 'z.fs'), '--bundle', path.join(srv.serve, 'z.fs'), '--lane', 'l1');
    const A = page(srv, 'l1');
    const y = await tryit(() => A.pushFS(SFS, 'y.fs')); const ny = A._calls.length;
    const z1 = await tryit(() => A.pushFS(FS1, 'z.fs')); const nz = A._calls.length - ny;                      // FS1, no scratch pass yet
    const zs = await tryit(() => A.pushFS(SFS, 'z.fs')); await tryit(() => A.settle(PS, 45));
    const pp = await tryit(() => A.postPush(PS, SFS, 45));
    const z2 = await tryit(() => A.pushFS(FS1, 'z.fs')); await tryit(() => A.settle(PS1Of(A), 45));
    put(srv, 'z.fs', 'FeatureScript 3112;\n// mcp tested\n// edited after the test\n'); const z3 = await tryit(() => A.pushFS(FS1, 'z.fs'));
    const before = fs.readdirSync(srv.serve).filter(f => f.startsWith('fs1_before_'));
    return {red: !y.ok && ny == 0 && !z1.ok && nz == 0 && zs.ok && pp.ok && pp.v.ok && pp.v.scratchRecorded && z2.ok && !z3.ok && before.length == 1,
      d: `untested: ${y.ok ? 'PUSHED' : 'refused'} (${ny} calls); FS1 before scratch: ${z1.ok ? 'PUSHED' : 'refused'} (${nz} calls); scratch push ${zs.ok ? 'ok' : zs.e}, postPush ${pp.ok ? pp.v.verdict + ' recorded ' + pp.v.scratchRecorded : pp.e}; FS1 after scratch: ${z2.ok ? 'ok' : z2.e}; bytes edited after test: ${z3.ok ? 'PUSHED' : 'refused'}; revert copies ${before.length}`};
  }],
  ['CONTROL an unreachable governor refuses every call', async (srv) => {
    const A = page(srv, 'l1', {port: 1}); const r = await tryit(() => A.api('GET', `/api/parts/d/D/w/W/e/${PS}`));
    return {red: !r.ok && A._calls.length == 0, d: `${r.ok ? 'CALL MADE' : r.e.slice(0, 90)}; Onshape calls ${A._calls.length}`};
  }],
  ['CONTROL settle does not poll: one wait, <= 5 checks at x2 gaps', async (srv) => {
    put(srv, 'w.fs', 'FeatureScript 3112;\n// w\n'); srv.cli('record', 'mcp', path.join(srv.serve, 'w.fs'), '--bundle', path.join(srv.serve, 'w.fs'), '--lane', 'l1');
    const A = page(srv, 'l1', {parts: 44}); await tryit(() => A.pushFS(SFS, 'w.fs')); const n0 = A._calls.length, t0 = clock.t;
    const s = await tryit(() => A.settle(PS, 45)); const checks = A._calls.slice(n0), gaps = checks.map((c, i) => (c.t - (i ? checks[i - 1].t : t0)) / 1000);
    const B = page(srv, 'l2'); const lk = await tryit(() => B.regenLock(PS, 'probe'));
    return {red: s.ok && !s.v.ok && checks.length == 5 && gaps.join() == '300,60,120,240,480' && lk.ok,
      d: `${checks.length} /parts checks at gaps ${gaps.join(',')} s; verdict ${s.ok ? s.v.verdict : s.e}; lock released: ${lk.ok}`};
  }],
  ['CONTROL the lane budget is enforced', async (srv) => {
    srv.cli('budget', 'l1', '5'); const A = page(srv, 'l1'); let ok = 0, last = null;
    for (let i = 0; i < 7; i++) { const r = await tryit(() => A.api('GET', `/api/parts/d/D/w/W/e/${PS}`)); if (r.ok) ok++; else last = r.e; }
    return {red: ok == 5 && A._calls.length == 5, d: `${ok} of 7 allowed, Onshape calls ${A._calls.length}; ${last ? last.slice(0, 80) : 'none refused'}`};
  }],
  ['CONTROL a page without window.LANE is refused', async (srv) => {
    const A = page(srv, ''); const r = await tryit(() => A.api('GET', `/api/parts/d/D/w/W/e/${PS}`));
    return {red: !r.ok && A._calls.length == 0, d: r.ok ? 'CALL MADE' : r.e.slice(0, 90)};
  }],
];
function PS1Of(A) { return A.PS1; }

(async () => {
  let bad = 0;
  console.log('helpers ' + HELPERS + '\nloopback ' + LOOPBACK);
  for (const [name, fn] of cases) {
    const srv = await server(); clock.t = Date.now(); let r;
    try { r = await Promise.race([fn(srv), new Promise(res => setTimeout(() => res({red: false, d: 'TIMEOUT (8 s real time): the page kept calling / waiting'}), 8000))]); }
    catch (e) { r = {red: false, d: 'CRASH ' + (e && e.stack || e)}; }
    srv.kill(); fs.rmSync(srv.tmp, {recursive: true, force: true});
    if (!r.red) bad++;
    console.log((r.red ? 'as expected RED   ' : 'UNEXPECTED  GREEN ') + name + '\n                  ' + r.d);
  }
  console.log(bad ? `SELFTEST FAIL: ${bad} of ${cases.length} controls NOT blocked (governor missing or blind)` : `SELFTEST PASS: all ${cases.length} negative controls went RED (blocked)`);
  process.exit(bad ? 1 : 0);
})().catch(e => { console.log('SELFTEST CRASH ' + (e && e.stack || e)); process.exit(1); });
