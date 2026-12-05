#!/usr/bin/env python3
"""carmount FS module tool (local only, stdlib). The modules are cm_*.fs in this folder; each declares its imports with
`//@cm-import <module>` lines (the Onshape import lines need element ids + microversions, filled by `studio`).

  python3 cmfs.py check                      static checks (exit 1 on any ERROR): see CHECKS below
  python3 cmfs.py flat <out.fs>              all modules in DAG order as ONE file (one header): input for fs_modules.py
  python3 cmfs.py bundle <stub.fs> <out.fs>  flat + fs_modules.py compose --stub: the text for mcp__onshape__test_feature
  python3 cmfs.py bundles                    every stubs/stub_*.fs -> stubs/out/t_*.fs, prints the size table (target <= 30 KB)
  python3 cmfs.py studio <ids.json> <dir>    push-ready studios: `//@cm-import X` -> export import(path : eid, version : mv)
                                             ids.json = {"cm_constants": {"eid": "...", "mv": "..."}, ...}; refuses blanks
  python3 cmfs.py sizes                      module sizes (target <= 40 KB each for put_featurescript)

CHECKS: header `FeatureScript 3112;` + std import; brace / paren / bracket balance (strings and comments skipped);
imports name real modules and form a DAG; every identifier defined in one of OUR modules is visible (defined in the module
or its import closure); no duplicate top-level names; NO MAGIC NUMBERS: a numeric literal outside cm_constants.fs (and the
named structural consts in cm_geom.fs) must be 0 / 1 / 2 / 0.5 or an array index; pitfalls (fSphere, INTERSECTION boolean,
evCollision, a plane() whose normal is not normalize()d or a known unit vector -> listed); constants never used (warning)."""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.expanduser('docs/agents/skills/gobabygo-onshape-cad')
HEADER = ['FeatureScript 3112;', 'import(path : "onshape/std/common.fs", version : "3112.0");']
IMP = re.compile(r'^//@cm-import\s+(\w+)\s*$')
TOP = re.compile(r'^(?:export\s+)?(?:const|function|enum|predicate|type)\s+([A-Za-z_]\w*)', re.M)
FEAT = re.compile(r'^export\s+const\s+([A-Za-z_]\w*)\s*=\s*define', re.M)
IDENT = re.compile(r'[A-Za-z_]\w*')
NUM = re.compile(r'(?<![\w.])(\d+\.\d+|\d+\.|\.\d+|\d+)(?:e-?\d+)?(?![\w.])')
ALLOWED = {'0', '1', '2', '0.5'}
UNIT_VEC = re.compile(r'^\s*-?\s*vector\(\s*-?[01]\s*,\s*-?[01]\s*,\s*-?[01]\s*\)')


def modules():
    return sorted(f[:-3] for f in os.listdir(HERE) if f.startswith('cm_') and f.endswith('.fs'))


def read(m):
    return open(os.path.join(HERE, m + '.fs'), encoding='utf-8').read()


def strip(src):
    """same length, comments and string contents blanked (newlines kept)"""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if src.startswith('//', i):
            j = src.find('\n', i)
            j = n if j < 0 else j
            out.append(' ' * (j - i)); i = j
        elif src.startswith('/*', i):
            j = src.find('*/', i + 2)
            j = n if j < 0 else j + 2
            out.append(re.sub(r'[^\n]', ' ', src[i:j])); i = j
        elif c == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == '\\' else 1
            out.append('"' + ' ' * (j - i - 1) + '"'); i = j + 1
        else:
            out.append(c); i += 1
    return ''.join(out)


def imports(m):
    return [IMP.match(l).group(1) for l in read(m).splitlines() if IMP.match(l)]


def order():
    """modules in DAG order; raises on a cycle or an unknown import"""
    mods, done, seen, res = modules(), set(), set(), []

    def visit(m, path):
        if m in done: return
        if m in seen: raise SystemExit('import CYCLE: ' + ' -> '.join(path + [m]))
        if m not in mods: raise SystemExit('unknown module imported: %s (from %s)' % (m, path[-1] if path else '?'))
        seen.add(m)
        for d in imports(m): visit(d, path + [m])
        done.add(m); res.append(m)
    for m in mods: visit(m, [])
    return res


def closure(m):
    out, todo = set(), list(imports(m))
    while todo:
        d = todo.pop()
        if d not in out:
            out.add(d); todo += imports(d)
    return out


def body(m):
    """module text without its header / import lines"""
    return '\n'.join(l for l in read(m).splitlines() if l.strip() not in HEADER and not IMP.match(l)) + '\n'


def cmd_check():
    errs, warns, info = [], [], []
    try:
        ordm = order()
    except SystemExit as e:
        print('ERROR', e); return 1
    defs = {}
    for m in ordm:
        src = read(m); lines = src.splitlines()
        if lines[:2] != HEADER: errs.append('%s: header must be exactly %s' % (m, HEADER))
        s = strip(src)
        for o, c in ('{}', '()', '[]'):
            depth = 0
            for ln, line in enumerate(s.splitlines(), 1):
                for ch in line:
                    depth += (ch == o) - (ch == c)
                    if depth < 0: errs.append('%s:%d: unbalanced %s' % (m, ln, c)); depth = 0
            if depth: errs.append('%s: %d unclosed %s' % (m, depth, o))
        for nm in TOP.findall(s) + FEAT.findall(s):
            if nm in defs and defs[nm] != m: errs.append('%s: %s already defined in %s' % (m, nm, defs[nm]))
            defs.setdefault(nm, m)
    used_consts = set()
    for m in ordm:
        s = strip(read(m)); vis = closure(m) | {m}
        own = set(TOP.findall(s))
        for ln, line in enumerate(s.splitlines(), 1):
            for w in set(IDENT.findall(line)):
                if w in defs and defs[w] not in vis:
                    errs.append('%s:%d: %s is defined in %s, which %s does not import' % (m, ln, w, defs[w], m))
                if w in defs and defs[w] == 'cm_constants' and m != 'cm_constants': used_consts.add(w)
            if m == 'cm_constants' or ln <= 2: continue
            if m == 'cm_geom' and re.match(r'^\s*export const [A-Z_]+ = [-\d.e]+;', line): continue
            idx = {mm.start(1) for mm in re.finditer(r'\[\s*(\d+)\s*\]', line)}
            for mm in NUM.finditer(line):
                if mm.group(0) in ALLOWED or mm.start(1) in idx: continue
                errs.append('%s:%d: magic number %s  | %s' % (m, ln, mm.group(0), line.strip()[:110]))
        # pitfalls
        for ln, line in enumerate(s.splitlines(), 1):
            if re.search(r'\bfSphere\(', line): errs.append('%s:%d: fSphere (use opSphere: memory pitfall)' % (m, ln))
            if 'BooleanOperationType.INTERSECTION' in line: errs.append('%s:%d: INTERSECTION changes body identity: trim by subtraction' % (m, ln))
            if re.search(r'\bevCollision\(', line): errs.append('%s:%d: evCollision throws on empty targets: use overlapVol' % (m, ln))
            for pm in re.finditer(r'\bplane\(', line):
                args, depth, cur = [], 0, ''
                for ch in line[pm.end():]:
                    if ch in '([': depth += 1
                    if ch in ')]':
                        if depth == 0: args.append(cur); break
                        depth -= 1
                    if ch == ',' and depth == 0: args.append(cur); cur = ''; continue
                    cur += ch
                if len(args) >= 2:
                    a = args[1].strip()
                    if not (a.startswith('normalize(') or UNIT_VEC.match(a) or a in ('ax', 'nn', 'z', 'pl.normal')):
                        info.append('%s:%d: plane() normal `%s` (check it is a unit vector)' % (m, ln, a[:50]))
    cdefs = [n for n, mm in defs.items() if mm == 'cm_constants']
    for line in strip(read('cm_constants')).splitlines():      # derived expressions use constants too
        mm = re.match(r'^export const \w+ = (.*);', line)
        if mm: used_consts |= {w for w in IDENT.findall(mm.group(1)) if w in defs}
    unused = sorted(set(cdefs) - used_consts)
    if unused: warns.append('constants never used by a module (%d): %s' % (len(unused), ' '.join(unused)))
    for e in errs: print('ERROR', e)
    for w in warns: print('WARN ', w)
    for i in info: print('INFO ', i)
    print('check: %d modules (%s), %d top-level names, %d ERROR, %d WARN' % (len(ordm), ' <- '.join(ordm), len(defs), len(errs), len(warns)))
    return 1 if errs else 0


def cmd_flat(out):
    txt = '\n'.join(HEADER) + '\n' + ''.join('// ======== module %s ========\n' % m + body(m) for m in order())
    open(out, 'w', encoding='utf-8').write(txt)
    return len(txt.encode())


def cmd_bundle(stub, out):
    flat = os.path.join(os.path.dirname(os.path.abspath(out)), '_flat_all.fs')
    cmd_flat(flat)
    r = subprocess.run([sys.executable, os.path.join(SK, 'scripts/fs_modules.py'), 'compose', flat, out, '--stub', stub], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit('compose failed for ' + stub)
    # the MCP call carries the code as model output tokens: drop comments and indentation (git keeps the commented modules)
    src = open(out, encoding='utf-8').read()
    keep = []
    for raw, bare in zip(src.splitlines(), strip(src).splitlines()):
        if not bare.strip():
            continue
        cut = len(bare.rstrip())                 # strip() blanked comments but kept string quotes, so this is safe
        line = raw[:cut].strip()
        bl = bare[:cut].strip()
        # squeeze runs of spaces outside strings (bare has the same layout with string contents blanked)
        buf, i = [], 0
        while i < len(line):
            if line[i] == ' ' and bl[i] == ' ' and i + 1 < len(line) and line[i + 1] == ' ' and bl[i + 1] == ' ':
                i += 1; continue
            buf.append(line[i]); i += 1
        keep.append(''.join(buf))
    open(out, 'w', encoding='utf-8').write('\n'.join(keep) + '\n')
    return len(open(out, 'rb').read())


def cmd_bundles():
    sd = os.path.join(HERE, 'stubs'); od = os.path.join(sd, 'out'); os.makedirs(od, exist_ok=True)
    rows = []
    for f in sorted(os.listdir(sd)):
        if f.startswith('stub_') and f.endswith('.fs'):
            out = os.path.join(od, 't_' + f[5:])
            n = cmd_bundle(os.path.join(sd, f), out)
            rows.append((f, n))
            print('%-22s -> stubs/out/%-18s %6d B %s' % (f, 't_' + f[5:], n, 'OK' if n <= 30000 else 'OVER 30 KB'))
    return 0 if all(n <= 30000 for _, n in rows) else 1


def cmd_studio(idsf, outd):
    ids = json.load(open(idsf)); os.makedirs(outd, exist_ok=True)
    for m in order():
        lines = []
        for l in read(m).splitlines():
            mm = IMP.match(l)
            if mm:
                d = ids.get(mm.group(1), {})
                if not d.get('eid') or not d.get('mv'): raise SystemExit('%s imports %s: eid / mv missing in %s' % (m, mm.group(1), idsf))
                l = 'export import(path : "%s", version : "%s");' % (d['eid'], d['mv'])
            lines.append(l)
        open(os.path.join(outd, m + '.fs'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
        print('%-14s %6d B' % (m, os.path.getsize(os.path.join(outd, m + '.fs'))))
    return 0


def cmd_sizes():
    for m in order():
        n = os.path.getsize(os.path.join(HERE, m + '.fs'))
        print('%-14s %6d B  imports %s %s' % (m, n, ','.join(imports(m)) or '-', '' if n <= 40000 else 'OVER 40 KB'))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == 'check': sys.exit(cmd_check())
    if a[0] == 'flat' and len(a) == 2: print(cmd_flat(a[1]), 'B'); sys.exit(0)
    if a[0] == 'bundle' and len(a) == 3: print(cmd_bundle(a[1], a[2]), 'B'); sys.exit(0)
    if a[0] == 'bundles': sys.exit(cmd_bundles())
    if a[0] == 'studio' and len(a) == 3: sys.exit(cmd_studio(a[1], a[2]))
    if a[0] == 'sizes': sys.exit(cmd_sizes())
    print(__doc__); sys.exit(2)
