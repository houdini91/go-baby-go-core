#!/usr/bin/env python3
"""Build the owner DECISION page (or a one-topic EXPLAINER) as ONE self-contained HTML file.

The pattern that worked with the owner (latch_rethink explainer, pinch_rule page, the r5c options page):
  the decision in one line -> the recommendation first, with why -> plain-words sections with sketches traced from real CAD
  cuts (section_svg.py) or renders of real STLs -> each option as "what you see and do / what the child touches / cost / risk"
  -> a trade-off table with coloured tags -> the concept proofs (PASS / FAIL from run_proofs.py) -> "when I'd pick the other
  one" -> the ONE question, shown exactly as it will be asked with AskUserQuestion.
Images are inlined (SVG as markup, PNG/JPG as data URIs), so the file can be published as an artifact or opened offline.
Also writes <out>.question.json: the AskUserQuestion payload, recommended option first.

page.json (see templates/decision_page.json):
{ "title", "subtitle", "decision",
  "recommendation": {"pick": "A", "headline": "...", "why": ["..."], "when_other": "..."},
  "sections": [{"h": "...", "text": "md-lite", "figs": ["x.svg", "y.png"], "caption": "..."}],
  "options": [{"key": "A", "name": "...", "sees": "...", "child": "...", "cost": "...", "risk": "...", "figs": [...], "proofs": "PROOFS_A.json"}],
  "tradeoffs": {"cols": ["", "A", "B"], "rows": [["Looks", "g:flush, one line", "w:12 mm float"]]},     # g: / w: / r: = green / amber / red tag
  "question": {"header": "Latch", "question": "...?", "options": [{"label": "...", "description": "..."}], "multiSelect": false} }
md-lite: blank line = paragraph, "- " = bullet, **bold**, `code`. Paths are relative to page.json.
usage: python build_page.py <page.json> <out.html>
"""
import os, sys, json, html, base64, re

CSS = """:root{--bg:#f7f5f0;--card:#fff;--ink:#222326;--muted:#5d6068;--line:#d9d4c9;--ok:#1f8a4c;--warn:#c77700;--red:#d0312d;
--redbg:rgba(208,49,45,.15);--child:#e07b39;--parent:#2b7fbf;--wing:#cfc8b8;--wingst:#7d7565;--kit:#b9b2e0;--kitst:#5b4fa0;
--pad:#8fa0b8;--padst:#3d4b63;--catch:#7cc495;--catchst:#2e7d4a;--skin:#f2c9a8;--skinst:#a8735a}
@media (prefers-color-scheme:dark){:root{--bg:#16181c;--card:#1f2228;--ink:#e9e7e2;--muted:#a6a9b0;--line:#3a3e46;--ok:#4cc27e;--warn:#f0a43a;
--red:#ff6b61;--redbg:rgba(255,107,97,.18);--child:#f2954f;--parent:#5aaee8;--wing:#5b5649;--wingst:#b4ab96;--kit:#4d4680;--kitst:#b3a9f0;
--pad:#46536a;--padst:#a9b8d0;--catch:#2f6e45;--catchst:#8fdcaa;--skin:#c9957a;--skinst:#f0c4a8}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:920px;margin:0 auto;padding:24px 18px 60px}h1{font-size:27px;margin:0 0 6px}h2{font-size:20px;margin:0 0 10px}
.mut{color:var(--muted)}.card{background:var(--card);border-radius:12px;padding:18px 20px;margin:16px 0;box-shadow:0 1px 3px #0002}
.rec{border-left:6px solid var(--ok)}.q{border:2px solid var(--parent)}.figs{display:flex;flex-wrap:wrap;gap:12px;margin:10px 0}
.figs>*{flex:1;min-width:260px}.figs img{max-width:100%;border-radius:8px}.cap{font-size:14px;color:var(--muted)}
table{border-collapse:collapse;width:100%;font-size:15px}td,th{padding:6px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.tag{display:inline-block;padding:1px 8px;border-radius:9px;font-size:13px;font-weight:600}
.g{background:#1f8a4c22;color:var(--ok)}.w{background:#c7770022;color:var(--warn)}.r{background:#d3333322;color:var(--red)}
.opt{display:grid;grid-template-columns:150px 1fr;gap:4px 12px}.opt b{color:var(--muted);font-weight:600}
code{font-size:14px;background:#8881;padding:0 4px;border-radius:4px}.pick{font-weight:700;color:var(--ok)}"""


def md(t):
    out = []
    for blk in re.split(r'\n\s*\n', (t or '').strip()):
        e = html.escape(blk)
        e = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e); e = re.sub(r'`(.+?)`', r'<code>\1</code>', e)
        lines = e.split('\n')
        if all(l.strip().startswith('- ') for l in lines if l.strip()):
            out.append('<ul>' + ''.join(f'<li>{l.strip()[2:]}</li>' for l in lines if l.strip()) + '</ul>')
        elif blk.strip():
            out.append('<p>' + '<br>'.join(lines) + '</p>')
    return ''.join(out)


def tag(cell):
    m = re.match(r'^([gwr]):(.*)$', cell or '')
    return f'<span class="tag {m.group(1)}">{html.escape(m.group(2).strip())}</span>' if m else md(cell).removeprefix('<p>').removesuffix('</p>')


def fig(base, p):
    f = os.path.join(base, p)
    if not os.path.exists(f):
        return f'<div class="tag r">missing figure {html.escape(p)}</div>'
    if f.endswith('.svg'):
        s = open(f).read(); return s[s.find('<svg'):]
    mime = 'image/png' if f.endswith('.png') else 'image/jpeg'
    return f'<img alt="{html.escape(os.path.basename(p))}" src="data:{mime};base64,{base64.b64encode(open(f, "rb").read()).decode()}">'


def figs(base, L, cap=None):
    if not L: return ''
    return '<div class="figs">' + ''.join(f'<div>{fig(base, p)}</div>' for p in L) + '</div>' + (f'<div class="cap">{md(cap)}</div>' if cap else '')


def proofs_table(base, p):
    f = os.path.join(base, p)
    if not os.path.exists(f):
        return '<p><span class="tag r">no proofs yet: this option has not passed gate 3</span></p>'
    R = json.load(open(f)); rows = []
    for c in R.get('checks', []):
        for r in c.get('rows', []):
            cls = {'PASS': 'g', 'FAIL': 'r'}.get(r['verdict'], 'w')
            rows.append(f"<tr><td>{html.escape(r['rule'])}</td><td>{html.escape(str(r['value']))}</td><td>{html.escape(r['limit'])}</td><td><span class='tag {cls}'>{r['verdict']}</span></td><td class='mut'>{html.escape(c.get('check', ''))}</td></tr>")
        if c.get('verdict') == 'UNDETERMINED':
            rows.append(f"<tr><td colspan=5><span class='tag w'>UNDETERMINED</span> {html.escape(c.get('check', ''))}: a control did not come back red, so this check can't be trusted yet</td></tr>")
    v = R.get('verdict', '?'); cls = {'PASS': 'g', 'FAIL': 'r'}.get(v, 'w')
    return f"<p>Concept proofs: <span class='tag {cls}'>{v}</span></p><table><tr><th>rule</th><th>measured</th><th>limit</th><th></th><th>check</th></tr>{''.join(rows)}</table>"


def main(src, out):
    J = json.load(open(src)); base = os.path.dirname(os.path.abspath(src)); B = []
    B.append(f"<h1>{html.escape(J['title'])}</h1><p class='mut'>{html.escape(J.get('subtitle', ''))}</p>")
    if J.get('decision'):
        B.append(f"<div class='card'><h2>What you're deciding</h2>{md(J['decision'])}</div>")
    R = J.get('recommendation')
    if R:
        B.append(f"<div class='card rec'><h2>My recommendation: <span class='pick'>{html.escape(R['pick'])}</span></h2><p><b>{html.escape(R.get('headline', ''))}</b></p>"
                 + ('<ul>' + ''.join(f'<li>{md(w)[3:-4]}</li>' for w in R.get('why', [])) + '</ul>' if R.get('why') else '') + '</div>')
    for s in J.get('sections', []):
        B.append(f"<div class='card'><h2>{html.escape(s['h'])}</h2>{md(s.get('text', ''))}{figs(base, s.get('figs'), s.get('caption'))}</div>")
    for o in J.get('options', []):
        rec = R and o['key'] == R['pick']
        g = ''.join(f"<b>{lab}</b><div>{md(o[k])}</div>" for k, lab in (('sees', 'You see and do'), ('child', 'The child touches'), ('cost', 'Cost'), ('risk', 'Risk')) if o.get(k))
        B.append(f"<div class='card{' rec' if rec else ''}'><h2>Option {html.escape(o['key'])}: {html.escape(o['name'])}{' (recommended)' if rec else ''}</h2>"
                 f"{figs(base, o.get('figs'), o.get('caption'))}<div class='opt'>{g}</div>{proofs_table(base, o['proofs']) if o.get('proofs') else ''}</div>")
    T = J.get('tradeoffs')
    if T:
        B.append("<div class='card'><h2>Side by side</h2><table><tr>" + ''.join(f'<th>{html.escape(c)}</th>' for c in T['cols']) + '</tr>'
                 + ''.join('<tr>' + ''.join(f'<td>{tag(c)}</td>' for c in row) + '</tr>' for row in T['rows']) + '</table></div>')
    if R and R.get('when_other'):
        B.append(f"<div class='card'><h2>When I'd pick differently</h2>{md(R['when_other'])}</div>")
    Q = J.get('question')
    if Q:
        B.append(f"<div class='card q'><h2>The question</h2><p><b>{html.escape(Q['question'])}</b></p><ol>"
                 + ''.join(f"<li><b>{html.escape(o['label'])}</b>: {html.escape(o.get('description', ''))}</li>" for o in Q['options'])
                 + "</ol><p class='mut'>Answer in the chat; the decision is logged in DECISIONS.md and not asked again.</p></div>")
        json.dump({'questions': [{'question': Q['question'], 'header': Q.get('header', 'Decision')[:12], 'multiSelect': Q.get('multiSelect', False),
                                  'options': Q['options']}]}, open(out + '.question.json', 'w'), indent=1)
    page = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{html.escape(J['title'])}</title><style>{CSS}</style></head><body><main>{''.join(B)}</main></body></html>")
    open(out, 'w').write(page)
    print(f'wrote {out} ({len(page) // 1024} KB)' + (f' and {out}.question.json' if Q else ''))


if __name__ == '__main__':
    if len(sys.argv) < 3: print(__doc__); sys.exit(2)
    main(sys.argv[1], sys.argv[2])
