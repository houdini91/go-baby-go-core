#!/usr/bin/env python3
"""fs_modules.py: split one big FeatureScript file into module files and join them back, byte-exact.
It can also compose a SMALL self-contained test bundle for the Onshape MCP (test_feature / test_featurescript).

Boundaries come from the file's own structure:
  * SECTIONS: column-0 banner comments `// ===... TITLE ===...` (r5c: ARM PATH, WING, KIT X, CHECK, FEATURES, ...).
    The prelude before the first banner is cut further at its `// ---- name ----` sub-banners (constants, helpers, ...).
  * CHUNKS: every top-level item (function / predicate / const / enum / type / import / annotation+feature), with its
    leading comments, found by a brace/paren/bracket depth scan that skips `//` comments and "strings".
A boundary is only ever placed at depth 0, so no module starts inside a function body.

usage:
  fs_modules.py split   <file.fs> <out dir>          writes NN_<slug>.fs per section + manifest.json (order, sha256, symbols)
  fs_modules.py split   <file.fs> <out dir> --group <map.json>
        GROUPED mode: one file per MODULE (e.g. constants / geom / wing / kit / latch / checks, see fs_modules_gbg.json);
        an item goes by symbol override, else by its section. Pieces carry `//@fsmod NNNN` marker lines so join can restore
        the original order. Prints the module dependency graph and any CYCLE (Feature Studio imports must be acyclic).
  fs_modules.py join    <module dir> <out file.fs>   restores the original order (manifest order, or markers); checks the sha256
  fs_modules.py verify  <file.fs> [scratch dir]      split + join to a temp dir, byte-compare with the original (exit 0 = identical)
  fs_modules.py list    <file.fs>                    sections and their top-level symbols, bytes, lines
  fs_modules.py deps    <file.fs> <symbol>...        transitive top-level symbols the given symbols use
  fs_modules.py compose <file.fs> <out.fs> <symbol>... [--stub stub.fs] [--header N]
        writes header (FeatureScript + imports + enums) + ONLY the chunks the symbols need (transitive) + an optional
        stub test feature: the input for mcp__onshape__test_feature. Each MCP call carries the code as model output
        tokens, so a 280 KB monolith costs ~80k tokens per call; a composed bundle is usually 5-40 KB.

Exit codes: 0 ok; 1 round-trip / sha mismatch; 2 usage or parse error (unbalanced depth = refuse, never guess).
Python 3 stdlib only. Never edits the input file.
"""
import hashlib, json, os, re, sys, tempfile

BANNER = re.compile(r'^// ?={5,} *([A-Za-z][^=]*?) *=+ *$')
SUBBANNER = re.compile(r'^// ?-{5,} +(.+?) +-{5,} *$')
DEF = re.compile(r'^(?:export\s+)?(function|predicate|const|enum|type|operator)\s+([A-Za-z_][A-Za-z0-9_]*)')
IMPORT = re.compile(r'^(?:export\s+)?(?:[A-Za-z_][A-Za-z0-9_]*::)?import\s*\(')
MULTI_CONST = re.compile(r'(?:^|;)\s*(?:export\s+)?const\s+([A-Za-z_][A-Za-z0-9_]*)')
EXPORTABLE = re.compile(rb'(^|;\s*)(?<!export )(const|function|predicate) (?=[A-Za-z_])')
IDENT = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')
FS_KEYWORDS = {'function', 'predicate', 'const', 'var', 'return', 'if', 'else', 'for', 'while', 'in', 'is', 'export', 'enum',
               'type', 'annotation', 'precondition', 'try', 'catch', 'throw', 'true', 'false', 'undefined', 'break',
               'continue', 'returns', 'typecheck', 'new', 'silent', 'import', 'as', 'map', 'array', 'string', 'number',
               'boolean'}


def slug(s):
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')[:40] or 'section'


def scan(lines):
    """Return per-line depth at line END and the code text of each line (comments and string bodies removed)."""
    depth, out, code = 0, [], []
    for ln in lines:
        s = ln.decode('utf-8')
        i, n, buf, instr = 0, len(s), [], False
        while i < n:
            c = s[i]
            if instr:
                if c == '\\':
                    i += 2; continue
                if c == '"':
                    instr = False
                i += 1; continue
            if c == '/' and i + 1 < n and s[i + 1] == '/':
                break
            if c == '/' and i + 1 < n and s[i + 1] == '*':
                raise SystemExit('parse: block comment at line %d not supported (refusing to guess)' % (len(out) + 1))
            if c == '"':
                instr = True; buf.append('""'); i += 1; continue
            if c in '({[':
                depth += 1
            elif c in ')}]':
                depth -= 1
                if depth < 0:
                    raise SystemExit('parse: depth < 0 at line %d' % (len(out) + 1))
            buf.append(c); i += 1
        if instr:
            raise SystemExit('parse: unterminated string at line %d' % (len(out) + 1))
        out.append(depth); code.append(''.join(buf))
    if depth != 0:
        raise SystemExit('parse: depth %d at end of file' % depth)
    return out, code


def read_lines(path):
    with open(path, 'rb') as f:
        data = f.read()
    return data, data.splitlines(keepends=True)


def chunks(lines):
    """Top-level items: list of dicts {start, end (exclusive), kind, name}. Leading comments/blank lines attach to the
    NEXT item; an `annotation {...}` attaches to the const/feature after it."""
    depth, code = scan(lines)
    items, i, n, pend = [], 0, len(lines), 0   # pend = first line not yet owned by an item
    while i < n:
        before = depth[i - 1] if i else 0
        c = code[i].strip()
        if before != 0 or not c:
            i += 1; continue
        start = pend
        kind, name = 'other', None
        m = DEF.match(c)
        if c.startswith('annotation'):
            # annotation block(s), then the item they decorate
            j = i + 1
            while j < n and not (depth[j - 1] == 0 and DEF.match(code[j].strip())):
                j += 1
            if j >= n:
                raise SystemExit('parse: annotation at line %d decorates nothing' % (i + 1))
            i = j
            c = code[i].strip()
            m = DEF.match(c)
        if m:
            kind, name = m.group(1), m.group(2)
        elif IMPORT.match(c):
            kind = 'import'
        elif c.startswith('FeatureScript'):
            kind = 'version'
        # extend to the end of the statement: depth back to 0 and the line ends a statement
        j = i
        while True:
            if depth[j] == 0:
                t = code[j].rstrip()
                if kind in ('function', 'predicate', 'enum', 'type', 'operator') and t.endswith('}'):
                    break
                if t.endswith(';') or (kind in ('function', 'predicate') and t.endswith('}')):
                    break
                if kind == 'other' and t.endswith('}'):
                    break
            j += 1
            if j >= n:
                raise SystemExit('parse: item at line %d never ends' % (i + 1))
        names = [name] if name else []
        if kind == 'const':   # `const A = 1;  const B = 2;` on one top-level line defines every name on it
            for q in range(i, j + 1):
                if q == i or depth[q - 1] == 0:
                    names += [x for x in MULTI_CONST.findall(code[q]) if x not in names]
        items.append({'start': start, 'end': j + 1, 'kind': kind, 'name': name, 'names': names, 'line': i + 1})
        pend = j + 1
        i = j + 1
    if pend < n:
        items.append({'start': pend, 'end': n, 'kind': 'trailer', 'name': None, 'names': [], 'line': pend + 1})
    return items, code


def sections(lines):
    """Section boundaries: banner lines (and prelude sub-banners) that sit at depth 0 BETWEEN items."""
    depth, _ = scan(lines)
    cuts, first_banner = [(0, 'header')], None
    for k, ln in enumerate(lines):
        s = ln.decode('utf-8').rstrip('\n')
        if k and depth[k - 1] != 0:
            continue
        m = BANNER.match(s)
        if m and k > 5:
            first_banner = first_banner if first_banner is not None else k
            cuts.append((k, m.group(1).strip()))
            continue
        m = SUBBANNER.match(s)
        if m and first_banner is None:
            cuts.append((k, m.group(1).strip()))
    return cuts


def do_split(src, outdir):
    data, lines = read_lines(src)
    cuts = sections(lines)
    items, code = chunks(lines)
    os.makedirs(outdir, exist_ok=True)
    mods = []
    for idx, (k, title) in enumerate(cuts):
        end = cuts[idx + 1][0] if idx + 1 < len(cuts) else len(lines)
        body = b''.join(lines[k:end])
        fn = '%02d_%s.fs' % (idx, slug(title))
        with open(os.path.join(outdir, fn), 'wb') as f:
            f.write(body)
        syms = [nm for it in items if k < it['line'] <= end for nm in it['names']]
        mods.append({'file': fn, 'title': title, 'first_line': k + 1, 'lines': end - k, 'bytes': len(body),
                     'sha256': hashlib.sha256(body).hexdigest(), 'symbols': syms})
    man = {'source': os.path.abspath(src), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
           'modules': mods,
           'note': 'NN_*.fs are raw source slices (no headers); join in this order. Edit a slice, then join and push.'}
    with open(os.path.join(outdir, 'manifest.json'), 'w') as f:
        json.dump(man, f, indent=1)
    return man


MARK = re.compile(rb'^//@fsmod (\d{4})\n', re.M)


def do_split_grouped(src, outdir, mapfile):
    data, lines = read_lines(src)
    g = json.load(open(mapfile))
    secs = [(re.compile(rx), mod) for rx, mod in g['sections']]
    over = g.get('symbols', {})
    cuts = sections(lines)
    items, defs, uses = symbol_index(lines)
    def sec_title(line0):
        t = cuts[0][1]
        for k, title in cuts:
            if k <= line0:
                t = title
        return t
    def module_of(it):
        for nm in it['names']:
            if nm in over:
                return over[nm]
        t = sec_title(it['line'] - 1)
        for rx, mod in secs:
            if rx.search(t):
                return mod
        raise SystemExit('group: no module for section %r (line %d): add it to %s' % (t, it['line'], mapfile))
    pieces = []          # [module, start, end]
    for it in items:
        mod = module_of(it)
        if pieces and pieces[-1][0] == mod and pieces[-1][2] == it['start']:
            pieces[-1][2] = it['end']
        else:
            pieces.append([mod, it['start'], it['end']])
    os.makedirs(outdir, exist_ok=True)
    order = g.get('modules') or sorted({p[0] for p in pieces})
    bufs = {m: [] for m in order}
    for n, (mod, a, b) in enumerate(pieces):
        if mod not in bufs:
            raise SystemExit('group: module %r not listed in "modules"' % mod)
        bufs[mod].append(b'//@fsmod %04d\n' % n + b''.join(lines[a:b]))
    mods = []
    for i, mod in enumerate(order):
        body = b''.join(bufs[mod]); fn = '%02d_%s.fs' % (i, mod)
        open(os.path.join(outdir, fn), 'wb').write(body)
        mods.append({'file': fn, 'title': mod, 'bytes': len(body), 'pieces': len(bufs[mod]),
                     'symbols': [nm for it in items if module_of(it) == mod for nm in it['names']]})
    # module dependency graph
    owner = {nm: module_of(it) for nm, it in defs.items()}
    edges = {}
    for it in items:
        a = module_of(it)
        for w in uses[id(it)]:
            b = owner[w]
            if b != a:
                edges.setdefault((a, b), set()).add(w)
    man = {'source': os.path.abspath(src), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'mode': 'grouped',
           'pieces': len(pieces), 'modules': mods,
           'edges': {'%s -> %s' % k: sorted(v) for k, v in sorted(edges.items())},
           'note': 'module files hold pieces behind //@fsmod NNNN markers; keep the markers; join restores the original order.'}
    json.dump(man, open(os.path.join(outdir, 'manifest.json'), 'w'), indent=1)
    return man, edges, order


def cycles(edges, order):
    graph = {m: {b for (a, b) in edges if a == m} for m in order}
    out, state = [], {}
    def dfs(u, path):
        state[u] = 1; path.append(u)
        for v in sorted(graph.get(u, ())):
            if state.get(v) == 1:
                out.append(path[path.index(v):] + [v])
            elif not state.get(v):
                dfs(v, path)
        path.pop(); state[u] = 2
    for m in order:
        if not state.get(m):
            dfs(m, [])
    return out


def do_join(moddir, out):
    with open(os.path.join(moddir, 'manifest.json')) as f:
        man = json.load(f)
    parts = []
    for m in man['modules']:
        with open(os.path.join(moddir, m['file']), 'rb') as f:
            parts.append(f.read())
    if man.get('mode') == 'grouped':
        got = {}
        for blob in parts:
            ms = list(MARK.finditer(blob))
            if blob and (not ms or ms[0].start() != 0):
                raise SystemExit('join: a module file does not start with a //@fsmod marker (markers removed?)')
            for k, mm in enumerate(ms):
                end = ms[k + 1].start() if k + 1 < len(ms) else len(blob)
                n = int(mm.group(1))
                if n in got:
                    raise SystemExit('join: piece %d appears twice' % n)
                got[n] = blob[mm.end():end]
        if sorted(got) != list(range(man['pieces'])):
            raise SystemExit('join: pieces missing: %s' % sorted(set(range(man['pieces'])) - set(got))[:20])
        parts = [got[n] for n in range(man['pieces'])]
    data = b''.join(parts)
    with open(out, 'wb') as f:
        f.write(data)
    same = hashlib.sha256(data).hexdigest() == man['sha256']
    return data, same, man


def symbol_index(lines):
    items, code = chunks(lines)
    defs = {}
    for it in items:
        for nm in it['names']:
            defs.setdefault(nm, it)
    uses = {}
    for it in items:
        body = ' '.join(code[it['start']:it['end']])
        uses[id(it)] = {w for w in IDENT.findall(body) if w in defs and w not in it['names']}
    return items, defs, uses


def closure(lines, names):
    items, defs, uses = symbol_index(lines)
    missing = [s for s in names if s not in defs]
    if missing:
        raise SystemExit('unknown top-level symbol(s): %s' % ', '.join(missing))
    seen, todo = set(), list(names)
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen.add(s)
        todo.extend(uses[id(defs[s])] - seen)
    return items, defs, seen


def main(a):
    if len(a) < 2:
        print(__doc__); return 2
    cmd = a[0]
    if cmd == 'split' and len(a) == 5 and a[3] == '--group':
        man, edges, order = do_split_grouped(a[1], a[2], a[4])
        for m in man['modules']:
            print('%-16s %7d B  %3d pieces  %d symbols' % (m['file'], m['bytes'], m['pieces'], len(m['symbols'])))
        for k, v in man['edges'].items():
            print('  uses %-22s %3d symbols: %s' % (k, len(v), ' '.join(v)[:110]))
        cy = cycles(edges, order)
        print('CYCLES (must be 0 before real Feature Studio imports): %d %s' % (len(cy), ' | '.join(' -> '.join(c) for c in cy)))
        return 0
    if cmd == 'verify' and len(a) == 5 and a[3] == '--group':
        src, tmp = a[1], a[2]
        do_split_grouped(src, os.path.join(tmp, 'gmods'), a[4])
        data, same, man = do_join(os.path.join(tmp, 'gmods'), os.path.join(tmp, 'gjoined.fs'))
        ok = data == open(src, 'rb').read()
        print('verify --group: %d modules, %d pieces; joined %d B: %s' % (len(man['modules']), man['pieces'], len(data),
              'BYTE-IDENTICAL' if ok else 'DIFFERENT'))
        return 0 if ok else 1
    if cmd == 'split' and len(a) == 3:
        man = do_split(a[1], a[2])
        for m in man['modules']:
            print('%-34s L%-5d %5d lines %7d B  %d symbols' % (m['file'], m['first_line'], m['lines'], m['bytes'], len(m['symbols'])))
        print('%d modules, %d bytes, sha256 %s' % (len(man['modules']), man['bytes'], man['sha256'][:16]))
        return 0
    if cmd == 'join' and len(a) == 3:
        data, same, man = do_join(a[1], a[2])
        print('joined %d modules -> %s (%d B); sha256 %s the split source' % (len(man['modules']), a[2], len(data),
              'MATCHES' if same else 'DIFFERS from (modules edited or changed since the split)'))
        return 0
    if cmd == 'verify' and len(a) in (2, 3):
        src = a[1]
        tmp = a[2] if len(a) == 3 else tempfile.mkdtemp(prefix='fsmod_')
        man = do_split(src, os.path.join(tmp, 'mods'))
        data, same, _ = do_join(os.path.join(tmp, 'mods'), os.path.join(tmp, 'joined.fs'))
        orig = open(src, 'rb').read()
        ok = data == orig
        print('verify: %d modules; joined %d B vs original %d B: %s (sha %s); work dir %s' % (
            len(man['modules']), len(data), len(orig), 'BYTE-IDENTICAL' if ok else 'DIFFERENT',
            'match' if same else 'mismatch', tmp))
        return 0 if ok else 1
    if cmd == 'list':
        data, lines = read_lines(a[1])
        cuts = sections(lines)
        items, _ = chunks(lines)
        for idx, (k, title) in enumerate(cuts):
            end = cuts[idx + 1][0] if idx + 1 < len(cuts) else len(lines)
            b = sum(len(x) for x in lines[k:end])
            syms = [nm for it in items if k < it['line'] <= end for nm in it['names']]
            print('%02d %-44s L%-5d %6d B  %s' % (idx, title[:44], k + 1, b, ' '.join(syms)[:200]))
        print('%d top-level items, %d sections' % (len(items), len(cuts)))
        return 0
    if cmd == 'deps' and len(a) >= 3:
        data, lines = read_lines(a[1])
        items, defs, seen = closure(lines, a[2:])
        tot, done = 0, set()
        for s in sorted(seen, key=lambda s: defs[s]['line']):
            it = defs[s]
            if id(it) in done:
                continue
            done.add(id(it)); b = sum(len(x) for x in lines[it['start']:it['end']]); tot += b
            print('L%-5d %-10s %-32s %6d B' % (it['line'], it['kind'], ','.join(it['names'])[:32], b))
        print('%d symbols in %d items, %d B (file %d B)' % (len(seen), len(done), tot, len(data)))
        return 0
    if cmd == 'compose' and len(a) >= 4:
        src, out = a[1], a[2]
        rest, stub, hdr = a[3:], None, None
        if '--stub' in rest:
            k = rest.index('--stub'); stub = rest[k + 1]; rest = rest[:k] + rest[k + 2:]
        if '--header' in rest:
            k = rest.index('--header'); hdr = int(rest[k + 1]); rest = rest[:k] + rest[k + 2:]
        data, lines = read_lines(src)
        if stub:   # the stub's own references count as roots too (e.g. a constant like XS used only by the stub)
            _, defs0, _ = symbol_index(lines)
            _, scode = scan(open(stub, 'rb').read().splitlines(keepends=True))
            rest = rest + sorted({w for w in IDENT.findall(' '.join(scode)) if w in defs0} - set(rest))
        items, defs, seen = closure(lines, rest)
        # always keep the version line + imports (the std import is what makes it compile)
        want_ids = {id(defs[s]) for s in seen}
        keep = [it for it in items if it['kind'] in ('version', 'import') or id(it) in want_ids]
        if hdr:
            keep = [it for it in items if it['start'] < hdr] + [it for it in keep if it['start'] >= hdr]
        keep = sorted({id(it): it for it in keep}.values(), key=lambda it: it['start'])
        depth, _ = scan(lines)
        out_lines = []
        for it in keep:
            for q in range(it['start'], it['end']):
                ln = lines[q]
                if (q == 0 or depth[q - 1] == 0) and not ln.lstrip().startswith(b'//'):
                    # test bundle only: export every top-level def so the compiler emits no "Unused declaration"
                    # notices -- when any notice exists, test_feature returns ONLY the notices and drops the console
                    ln = EXPORTABLE.sub(lambda m: m.group(1) + b'export ' + m.group(2) + b' ', ln)
                out_lines.append(ln)
        body = b''.join(out_lines)
        if stub:
            body += b'\n// ---- stub test feature (' + os.path.basename(stub).encode() + b') ----\n' + open(stub, 'rb').read()
        with open(out, 'wb') as f:
            f.write(body)
        print('composed %s: %d items, %d B (from %d B, %.0f%%)%s' % (out, len(keep), len(body), len(data),
              100.0 * len(body) / len(data), ' + stub' if stub else ''))
        return 0
    print(__doc__); return 2


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except SystemExit as e:
        if isinstance(e.code, str):      # parse / unknown-symbol errors: message + exit 2, never a partial file
            print('fs_modules: ' + e.code, file=sys.stderr); sys.exit(2)
        raise
