#!/usr/bin/env python3
"""Build the side-pad build pack and the parts checklist (A4 PDFs) from the markdown sources.

    python3 release/build.py              # build both PDFs (TO FILL boxes where content is missing)
    python3 release/build.py --check      # build, then exit 1 if anything is unfinished
    python3 release/build.py --check --strict-stl   # also fail on STL files missing from stl/
    python3 release/build.py --selftest   # prove the check: fails on this tree, passes on a filled-in temp copy

Run from anywhere; paths are relative to models/seating/laterals/. Needs python-markdown and google-chrome (headless
--print-to-pdf); pdftoppm for --png. Which file feeds which section: release/buildpack.toml. No fact is written here.
"""
import argparse
import datetime
import html
import itertools
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
LAT = HERE.parent                          # models/seating/laterals
TOFILL_LABEL = "TO FILL after the final CAD"
BRACES = re.compile(r"\{([^{}]*,[^{}]*)\}")


# ------------------------------------------------------------------ helpers
def esc(s):
    return html.escape(str(s), quote=True)


def rel(p):
    try:
        return str(Path(p).resolve().relative_to(LAT))
    except ValueError:
        return os.path.relpath(Path(p).resolve(), LAT)


def expand(pattern):
    """'A-{L,R}-{S,L}' -> the 4 names."""
    parts = BRACES.split(pattern)
    lits, choices = parts[0::2], [c.split(",") for c in parts[1::2]]
    out = []
    for combo in itertools.product(*choices):
        s = lits[0]
        for c, lit in zip(combo, lits[1:]):
            s += c + lit
        out.append(s)
    return out


def strip_md(s):
    s = re.sub(r"\*\*(.*?)\*\*", r"\1", s)
    s = re.sub(r"`(.*?)`", r"\1", s)
    return s.strip()


def md_tables(text, heading_prefix=None):
    """Tables (list of dicts) in text, or only the first one after the heading starting with heading_prefix."""
    lines = text.splitlines()
    i = 0
    if heading_prefix is not None:
        for i, ln in enumerate(lines):
            if ln.startswith(heading_prefix):
                break
        else:
            return None
    tables, cur = [], []
    for ln in lines[i:] + [""]:
        if ln.lstrip().startswith("|"):
            cur.append(ln)
            continue
        if cur:
            hdr = [c.strip() for c in cur[0].strip().strip("|").split("|")]
            rows = []
            for r in cur[2:]:
                cells = [c.strip() for c in r.strip().strip("|").split("|")]
                rows.append(dict(zip(hdr, cells + [""] * (len(hdr) - len(cells)))))
            tables.append((hdr, rows))
            cur = []
            if heading_prefix is not None:
                return tables[0]
    return tables


def demote(md_text, top=2):
    """Shift the headings in md_text so its highest becomes level `top`."""
    lv = [len(m.group(1)) for m in re.finditer(r"^(#{1,6}) ", md_text, re.M)]
    if not lv:
        return md_text
    shift = top - min(lv)
    return re.sub(r"^(#{1,6}) ", lambda m: "#" * max(1, min(6, len(m.group(1)) + shift)) + " ", md_text, flags=re.M)


# ------------------------------------------------------------------ the build
class Pack:
    def __init__(self, today=None):
        self.cfg = tomllib.loads((HERE / "buildpack.toml").read_text())
        self.meta = self.cfg["pack"]
        self.today = today or datetime.date.today().isoformat()
        self.todo = []          # (section, kind, text, data)
        self.errors = []        # hard problems (missing source / anchor)
        self.images = []        # (path, exists)
        self.section = "-"
        self._files = {}
        self.bom = self._load_bom()

    # --- bookkeeping
    def fill_box(self, text, kind="block", data=None, img=False):
        self.todo.append((self.section, kind, text, data))
        cls = "tofill img" if img else "tofill"
        return f'<div class="{cls}"><div class="tf-h">{TOFILL_LABEL}</div><div>{text}</div></div>'

    def fill_inline(self, text, kind="inline", data=None):
        self.todo.append((self.section, kind, text, data))
        return f'<span class="tofill-i">TO FILL: {esc(text)}</span>'

    MARKS = {"cad-check": ("CHECK after final CAD", "check"), "owner": ("OWNER CONFIRM", "owner")}
    MARK_RE = re.compile(r"\[(CHECK after final CAD|OWNER CONFIRM):?\s*([^\]]*)\]")

    def mark(self, kind, text):
        """A value the CAD lane may still change (cad-check) or one only the owner can settle (owner): both fail the check."""
        label, cls = self.MARKS[kind]
        self.todo.append((self.section, kind, text or label, text))
        return f'<span class="tofill-i {cls}">{label}{": " + esc(text) if text else ""}</span>'

    def marks(self, h, unescape=True):
        return self.MARK_RE.sub(lambda m: self.mark("cad-check" if m.group(1).startswith("CHECK") else "owner",
                                                    html.unescape(m.group(2)) if unescape else m.group(2)), h)

    def read(self, f):
        p = (LAT / f).resolve()
        if p not in self._files:
            if not p.exists():
                self._files[p] = None
            else:
                self._files[p] = p.read_text()
        return self._files[p]

    # --- sources
    def extract(self, part):
        f = part["file"]
        text = self.read(f)
        if text is None:
            self.errors.append(f"{self.section}: source file missing: {f}")
            return None
        lines = text.splitlines()
        if "heading" in part:
            h = part["heading"]
            for i, ln in enumerate(lines):
                if ln.startswith(h):
                    lvl = len(ln) - len(ln.lstrip("#"))
                    j = i + 1
                    while j < len(lines):
                        m = re.match(r"^(#{1,6}) ", lines[j])
                        if m and len(m.group(1)) <= lvl:
                            break
                        j += 1
                    return "\n".join(lines[i + 1:j]).strip("\n")
            self.errors.append(f"{self.section}: heading not found in {f}: {h!r}")
            return None
        if "start" in part:
            st = re.compile(part["start"])
            en = re.compile(part["end"]) if "end" in part else re.compile(r"^\s*$")
            for i, ln in enumerate(lines):
                if st.search(ln):
                    j = i + 1
                    while j < len(lines) and not en.search(lines[j]):
                        j += 1
                    return "\n".join(lines[i:j]).strip("\n")
            self.errors.append(f"{self.section}: start line not found in {f}: {part['start']!r}")
            return None
        return text

    def subst(self, md_text):
        def rep(m):
            kind, a, b = m.group(1), m.group(2), m.group(3)
            if kind == "const":
                src = self.read(a)
                mm = src and re.search(rf"^{re.escape(b)}\s*=\s*([^#\n]+)", src, re.M)
                if not mm:
                    return f"[TO FILL: constant {b} in {a}]"
                v = mm.group(1).strip()
                try:
                    fv = float(v)
                    v = f"{fv:g}"
                except ValueError:
                    pass
                return v
            row = self.bom_row(a)
            if not row or not row.get(b):
                return f"[TO FILL: BOM {a} {b}]"
            return strip_md(row[b])
        return re.sub(r"\{\{(const|bom):([^:}]+):([^}]+)\}\}", rep, md_text)

    def render_md(self, md_text):
        md_text = self.subst(md_text)
        # each "> TO FILL" blockquote becomes its own box (markdown would merge neighbouring quotes)
        boxes = []
        def grab(m):
            inner = re.sub(r"^>\s?", "", m.group(0), flags=re.M)
            inner = re.sub(r"^TO FILL:?\s*", "", inner)
            boxes.append(markdown.markdown(inner))
            return f"\n\nTOFILLBOX{len(boxes) - 1}X\n\n"
        md_text = re.sub(r"^> ?TO FILL.*(?:\n>.*)*", grab, md_text, flags=re.M)
        # a list straight after a paragraph line needs a blank line for python-markdown
        md_text = re.sub(r"^([^\s|>#-][^\n]*)\n(\s{0,3}(?:\d+\.|[-*]) )", r"\1\n\n\2", md_text, flags=re.M)
        h = markdown.markdown(md_text, extensions=["tables", "sane_lists", "fenced_code"])
        h = re.sub(r"<p>TOFILLBOX(\d+)X</p>",
                   lambda m: self.fill_box(boxes[int(m.group(1))], "block",
                                           re.sub("<[^>]+>", " ", boxes[int(m.group(1))]).strip()), h)
        h = re.sub(r"\[TO FILL:?\s*([^\]]*)\]", lambda m: self.fill_inline(html.unescape(m.group(1))), h)
        h = self.marks(h)
        h = re.sub(r'<a href="[^"]*">(.*?)</a>', r"\1", h)       # no dead relative links in a PDF
        return h

    def image(self, f, caption):
        p = (LAT / f).resolve()
        ok = p.exists()
        self.images.append((rel(p), ok))
        if not ok:
            return self.fill_box(f"Image missing: <code>{esc(rel(p))}</code><br>{esc(caption)}", "image", rel(p), img=True)
        return f'<figure><img src="{p.as_uri()}"><figcaption>{esc(caption)}</figcaption></figure>'

    # --- BOM
    def _load_bom(self):
        text = self.read(self.meta["bom"]) or ""
        pr = md_tables(text, "## Printed parts")
        bo = md_tables(text, "## Bought and stock items")
        notes = re.search(r"^Notes\n((?:[-\s].*\n?)+)", text, re.M)
        return {"printed": pr[1] if pr else [], "bought": bo[1] if bo else [],
                "notes": notes.group(1) if notes else None}

    def bom_row(self, partno):
        for r in self.bom["printed"] + self.bom["bought"]:
            if strip_md(r.get("Part no.", "")) == partno:
                return r
        return None

    def orientations(self):
        """Part code -> rows of the first 'Part | Orientation' table in PRINT_GUIDE.md; codes it lacks (shared tools)
        may come from the same kind of table in [pack] print_extra."""
        out = {}
        for i, f in enumerate([self.meta["print_guide"]] + ([self.meta["print_extra"]] if self.meta.get("print_extra") else [])):
            found = {}
            for hdr, rows in md_tables(self.read(f) or ""):
                if hdr[:2] != ["Part", "Orientation"]:
                    continue
                for r in rows:
                    m = re.match(r"([A-Z]+)(?:-[A-Z]+)?\b", r["Part"])
                    if m:
                        found.setdefault(m.group(1), []).append(r)
                break
            for c, rows in found.items():
                if i == 0 or c not in out:
                    out[c] = rows
        return out

    @staticmethod
    def code(partno):
        m = re.match(r"GBG-SP-([A-Z0-9]+)", strip_md(partno))
        return m.group(1) if m else None

    def cell(self, s):
        h = self.render_md(s)
        return re.sub(r"^<p>(.*)</p>$", r"\1", h.strip(), flags=re.S)

    def bom_printed_html(self):
        rows = self.bom["printed"]
        if not rows:
            return self.fill_box("BOM printed-parts table not found in " + esc(self.meta["bom"]))
        ori = self.orientations()
        out = ['<h2>Printed parts</h2><table class="bom printed"><thead><tr><th>Part no.</th><th>Part</th><th>Material</th>'
               '<th>Per side</th><th>Full kit</th><th>Print orientation</th></tr></thead>']
        for r in rows:
            pn = r.get("Part no.", "")
            c = self.code(pn)
            if c in ori:
                o = "<br>".join((self.cell(x["Part"]) + ": " if len(ori[c]) > 1 else "") + self.cell(x["Orientation"])
                                for x in ori[c])
            else:
                o = self.fill_inline(f"print orientation for {c} in PRINT_GUIDE.md", "orient", c)
            out.append(f"<tr><td class=pn>{self.cell(pn)}</td><td>{self.cell(r.get('Part', ''))}</td>"
                       f"<td>{self.cell(r.get('Material / colour', ''))}</td><td>{self.cell(r.get('Per side fitted', ''))}</td>"
                       f"<td>{self.cell(r.get('Full kit', ''))}</td><td>{o}</td></tr>")
        out.append("</table>")
        return "".join(out)

    def flag(self, src, pn):
        s = strip_md(src)
        if s.startswith("BOUGHT"):
            return '<span class="flag buy">OWNER BUYS</span> ' + esc(s[6:].strip(" ()"))
        if s.startswith("STOCK"):
            return '<span class="flag stock">FROM STOCK</span> ' + esc(s[5:].strip(" ()"))
        if s.startswith("OWNER CONFIRM"):
            self.todo.append((self.section, "owner-flag", f"{pn}: {s}", pn))
            return '<span class="flag owner">OWNER CONFIRM</span> ' + esc(s[13:].strip(" :()"))
        return esc(s) + " " + self.fill_inline(f"flag {pn} BOUGHT or STOCK in the BOM", "flag", pn)

    def bom_bought_html(self):
        rows = self.bom["bought"]
        if not rows:
            return self.fill_box("BOM bought/stock table not found in " + esc(self.meta["bom"]))
        out = ['<h2>Bought and from-stock items</h2><table class="bom bought"><thead><tr><th>Part no.</th><th>Item</th>'
               '<th>Per side</th><th>Full kit</th><th>Source</th></tr></thead>']
        for r in rows:
            pn = strip_md(r.get("Part no.", ""))
            out.append(f"<tr><td class=pn>{self.cell(r['Part no.'])}</td><td>{self.cell(r.get('Item', ''))}</td>"
                       f"<td>{self.cell(r.get('Per side fitted', ''))}</td><td>{self.cell(r.get('Full kit', ''))}</td>"
                       f"<td>{self.flag(r.get('Source', ''), pn)}</td></tr>")
        out.append("</table>")
        return "".join(out)

    def history_html(self, part):
        text = self.read(part["file"]) or ""
        rows = []
        for m in re.finditer(r"^# (.+?)\s*\((\d{4}-\d{2}-\d{2})[^)]*\)(.*)$", text, re.M):
            rows.append((m.group(2), (m.group(1).rstrip(": ") + m.group(3)).strip()))
        if not rows:
            return self.fill_box(f"no dated top-level headings in {esc(part['file'])}")
        t = ['<table class="bom"><tr><th>Date</th><th>Round</th></tr>']
        t += [f"<tr><td class=pn>{d}</td><td>{esc(n)}</td></tr>" for d, n in rows]
        return "".join(t) + "</table>"

    # --- sections
    def section_html(self, sec, n):
        self.section = sec["title"]
        body = []
        if not sec.get("confirmed", False):
            srcs = ", ".join(sorted({p["file"] for p in sec.get("parts", []) if "file" in p}
                                    | ({self.meta["bom"]} if any(p.get("kind", "").startswith("bom") for p in sec["parts"]) else set())))
            body.append(self.fill_box(
                f"This section shows the current, pre-final content of <code>{esc(srcs)}</code>. Check it against the "
                f"final design, fix the source, then set <code>confirmed = true</code> for section "
                f"<code>{esc(sec['id'])}</code> in <code>release/buildpack.toml</code>.", "confirm", sec["id"]))
        for p in sec.get("parts", []):
            k = p.get("kind")
            if k == "bom_printed":
                body.append(self.bom_printed_html())
            elif k == "bom_bought":
                body.append(self.bom_bought_html())
            elif k == "bom_notes":
                body.append("<h2>Notes</h2>" + (self.render_md(self.bom["notes"]) if self.bom["notes"]
                                                 else self.fill_box("BOM notes not found")))
            elif k == "history":
                body.append(self.history_html(p))
            else:
                t = self.extract(p)
                body.append(self.render_md(demote(t)) if t is not None
                            else self.fill_box(f"source not found: <code>{esc(p['file'])}</code> "
                                               f"{esc(p.get('heading', p.get('start', '')))}", "source", p["file"]))
        imgs = sec.get("images", [])
        if imgs:
            body.append('<div class="figs">' + "".join(self.image(i["file"], i["caption"]) for i in imgs) + "</div>")
        notes = []
        for p in sec.get("parts", []):
            nm = p.get("file", self.meta["bom"]) + (f" § {p['heading'].lstrip('# ')}" if "heading" in p else "")
            if nm not in notes:
                notes.append(nm)
        src_note = "; ".join(notes)
        return (f'<section id="{esc(sec["id"])}"><h1><span class="num">{n}</span> {esc(sec["title"])}</h1>'
                f'<p class="src">Source: {esc(src_note)}</p>' + "".join(body) + "</section>")

    def git_rev(self):
        try:
            r = subprocess.run(["git", "-C", str(LAT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
            d = subprocess.run(["git", "-C", str(LAT), "status", "--porcelain", "."], capture_output=True, text=True)
            return r.stdout.strip() + (" + local changes" if d.stdout.strip() else "") if r.returncode == 0 else "n/a"
        except OSError:
            return "n/a"

    def cover_html(self, toc, ntodo_marker):
        self.section = "Cover"
        m = self.meta
        def field(key, what):
            return esc(m[key]) if m.get(key) else self.fill_inline(f"{what} (buildpack.toml [pack] {key})", "meta", key)
        rows = [("Version", esc(m["version"])), ("Status", esc(m["status"])), ("Release date", field("release_date", "release date")),
                ("Built", esc(self.today)), ("Git", esc(self.git_rev())), ("CAD", field("onshape", "Onshape version"))]
        t = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows)
        img = self.image(m["cover_image"], "The side pads on the chair")
        lis = "".join(f'<li><span class="num">{n}</span> {esc(s)}</li>' for n, s in toc)
        return (f'<section class="cover"><div class="kicker">GoBabyGo · GbG_chair_forth · lateral trunk supports</div>'
                f'<h1 class="title">{esc(m["title"])}</h1><table class="meta">{t}</table>{img}'
                f'<div class="warn"><b>PRE-FIRST-PRINT.</b> Do not use with a child until the parts are printed, load-tested '
                f'and fitted by a PT/OT.</div>{ntodo_marker}<h2>Contents</h2><ol class="toc">{lis}</ol></section>')

    def build_html(self):
        secs = self.cfg["section"]
        toc = [(i + 1, s["title"]) for i, s in enumerate(secs)]
        marker = "@@TODO_SUMMARY@@"
        cover = self.cover_html(toc, marker)
        body = [self.section_html(s, i + 1) for i, s in enumerate(secs)]
        if self.todo:
            items = "".join(f"<tr><td>{esc(s)}</td><td>{esc(k)}</td><td>{esc(re.sub(' +', ' ', re.sub('<[^>]+>', ' ', t)))}</td></tr>"
                            for s, k, t, _ in self.todo)
            body.append(f'<section><h1>Open items ({len(self.todo)})</h1><p>Generated list; the release check '
                        f'fails while any remain.</p><table class="bom todo"><tr><th>Section</th><th>Kind</th><th>What'
                        f'</th></tr>{items}</table></section>')
            summ = (f'<div class="tofill"><div class="tf-h">Draft: {len(self.todo)} open items (TO FILL, CHECK after final CAD, OWNER CONFIRM)</div>'
                    f'<div>Listed at the end of the pack. Run <code>python3 release/build.py --check</code>.</div></div>')
        else:
            summ = ""
        cover = cover.replace(marker, summ)
        return page(self.meta["title"], cover + "".join(body), footer=f'{self.meta["title"]} · {self.today}')

    # --- checklist (one A4 page)
    def checklist_html(self):
        self.section = "Checklist"
        def short(s):
            s = re.sub(r"\s*\[(CHECK after final CAD|OWNER CONFIRM)[^\]]*\]", "", strip_md(s))
            s = re.sub(r"\s*\([^)]*\)", "", s)
            s = re.split(r",| \+ |: | -- ", s)[0].strip()
            return s
        def q(s):
            s = re.sub(r"\s*\([^)]*\)", "", strip_md(s)).strip()
            return self.marks(esc(re.sub(r"\[(CHECK after final CAD|OWNER CONFIRM)[^\]]*\]", r"[\1]", s)))
        pr = "".join(f'<tr><td class=box>☐</td><td class=box>☐</td><td class=pn>{esc(strip_md(r["Part no."]))}</td>'
                     f'<td>{esc(short(r.get("Part", "")))}</td><td class=q>{q(r.get("Per side fitted", ""))}</td>'
                     f'<td class=q>{q(r.get("Full kit", ""))}</td></tr>' for r in self.bom["printed"])
        def src(s):
            s = strip_md(s)
            if s.startswith("OWNER CONFIRM"):
                self.todo.append((self.section, "owner-flag", s, None))
                return '<span class="tofill-i owner">OWNER CONFIRM</span>'
            return ("OWNER BUYS" if s.startswith("BOUGHT") else "STOCK" if s.startswith("STOCK")
                    else self.fill_inline("BOUGHT / STOCK", "flag", s))
        bo = "".join(f'<tr><td class=box>☐</td><td class=box>☐</td><td class=pn>{esc(strip_md(r["Part no."]))}</td>'
                     f'<td>{esc(short(r.get("Item", "")))}</td><td class=q>{q(r.get("Per side fitted", ""))}</td>'
                     f'<td class=q>{q(r.get("Full kit", ""))}</td><td class=q>{src(r.get("Source", ""))}</td></tr>'
                     for r in self.bom["bought"])
        draft = "" if all(s.get("confirmed") for s in self.cfg["section"] if s["id"] == "bom") else \
            '<div class="tofill-i block">DRAFT: built from the pre-final BOM. TO FILL after the final CAD.</div>'
        if draft:
            self.todo.append(("Checklist", "confirm", "checklist built from an unconfirmed BOM", "bom"))
        body = (f'<section class="checklist"><h1>{esc(self.meta["title"].replace("Build Pack", "Parts and hardware checklist"))}</h1>'
                f'<p class="src">Version {esc(self.meta["version"])} · built {esc(self.today)} · source '
                f'{esc(self.meta["bom"])}. Tick <b>got</b> when you have it and <b>fitted</b> when it is on the kit. '
                f'OWNER BUYS = the owner adds it to the cart (check the cart first). STOCK = home stock; screws and nuts '
                f'come from stock.</p>{draft}'
                f'<h2>Printed parts (PETG)</h2><table class="ck"><tr><th>got</th><th>fitted</th><th>Part no.</th><th>Part</th>'
                f'<th>per side</th><th>full kit</th></tr>{pr}</table>'
                f'<h2>Bought and from-stock items</h2><table class="ck"><tr><th>got</th><th>fitted</th><th>Part no.</th>'
                f'<th>Item</th><th>per side</th><th>full kit</th><th>source</th></tr>{bo}</table></section>')
        return page("checklist", body, footer=f'{self.meta["title"]} · checklist · {self.today}', extra_class="ck-page")

    # --- STL names list
    def stl_check(self, strict):
        errs, warns = [], []
        text = self.read(self.meta["stl_list"])
        if text is None:
            return [f"STL names list missing: {self.meta['stl_list']}"], []
        t = md_tables(text)
        rows = t[0][1] if t else []
        names = {strip_md(r.get("Part no.", "")): r for r in rows}
        bom_pns = [strip_md(r.get("Part no.", "")) for r in self.bom["printed"]]
        for pn in bom_pns:
            if pn not in names:
                errs.append(f"BOM printed part {pn} has no row in {self.meta['stl_list']}")
        for pn in names:
            if pn not in bom_pns:
                warns.append(f"STL list row {pn} is not in the BOM (stale?)")
        stl_dir = (LAT / self.meta["stl_list"]).parent
        missing = 0
        for pn, r in names.items():
            for f in re.findall(r"`([^`]+\.stl)`", r.get("Expected STL file(s)", "")):
                for name in expand(f):
                    if "*" in name:
                        continue
                    if not (stl_dir / name).exists():
                        missing += 1
        if missing:
            (errs if strict else warns).append(f"{missing} expected STL files are not in stl/ yet")
        return errs, warns


CSS = (HERE / "style.css")


def page(title, body, footer, extra_class=""):
    css = CSS.read_text().replace("@@FOOTER@@", footer.replace('"', "'"))
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{esc(title)}</title><style>{css}</style></head>'
            f'<body class="{extra_class}">{body}</body></html>')


def chrome():
    for c in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        if shutil.which(c):
            return c
    sys.exit("need google-chrome or chromium for --print-to-pdf")


def to_pdf(html_path, pdf_path):
    with tempfile.TemporaryDirectory() as prof:
        r = subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={prof}",
                            "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                           capture_output=True, text=True, timeout=180)
    if not Path(pdf_path).exists():
        sys.exit(f"chrome did not write {pdf_path}:\n{r.stderr[-2000:]}")


def pdf_pages(pdf):
    try:
        r = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True)
        m = re.search(r"^Pages:\s+(\d+)", r.stdout, re.M)
        if m:
            return int(m.group(1))
    except OSError:
        pass
    return len(re.findall(rb"/Type\s*/Page[^s]", Path(pdf).read_bytes()))


def build(args):
    pack = Pack(today=args.date)
    bdir = HERE / "_build"
    bdir.mkdir(exist_ok=True)
    out = LAT / pack.meta["out"]
    ck = LAT / pack.meta["checklist_out"]
    (bdir / "buildpack.html").write_text(pack.build_html())
    (bdir / "checklist.html").write_text(pack.checklist_html())
    if not args.no_pdf:
        to_pdf(bdir / "buildpack.html", out)
        to_pdf(bdir / "checklist.html", ck)
        print(f"wrote {rel(out)} ({pdf_pages(out)} pages), {rel(ck)} ({pdf_pages(ck)} page(s))")
        if args.png:
            for pdf, stem, last in ((out, "buildpack", 3), (ck, "checklist", 1)):
                subprocess.run(["pdftoppm", "-png", "-r", "70", "-f", "1", "-l", str(last), str(pdf),
                                str(bdir / stem)], check=True)
            print(f"page PNGs in {rel(bdir)}/")
    if not args.check:
        if pack.todo:
            print(f"{len(pack.todo)} TO FILL items (run with --check for the list)")
        return 0
    errs, warns = list(pack.errors), []
    for s, k, t, _ in pack.todo:
        errs.append(f"TO FILL [{s}] ({k}) " + re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", t)).strip()[:150])
    for p, ok in pack.images:
        if not ok:
            errs.append(f"image missing: {p}")
    e2, w2 = pack.stl_check(args.strict_stl)
    errs += e2
    warns += w2
    if not args.no_pdf and pdf_pages(ck) != 1:
        errs.append(f"checklist is {pdf_pages(ck)} pages, must be 1")
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("FAIL ", e)
    print(f"CHECK {'FAILED' if errs else 'PASSED'}: {len(errs)} problems, {len(warns)} warnings")
    return 1 if errs else 0


# ------------------------------------------------------------------ self-test
COPY = ["*.md", "release", "stl", "review", "viewer/review_r5c/*.md",
        "../headrest/generator/rod_cutting_gauge.py", "../headrest/review/rod_cutting_gauge.png"]


def selftest(args):
    """Fail on this tree; pass on a temp copy where every TO FILL is filled in; fail again for each removed piece."""
    def run(root, *extra):
        r = subprocess.run([sys.executable, str(root / "models/seating/laterals/release/build.py"), "--check",
                            *extra], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    real = LAT.parents[2]
    code, out = run(real, "--no-pdf")
    print(f"[1] this tree: exit {code}, {out.strip().splitlines()[-1]}")
    ok = code == 1
    with tempfile.TemporaryDirectory(dir=args.tmp) as td:
        root = Path(td)
        dst_lat = root / "models/seating/laterals"
        for pat in COPY:
            for src in sorted(LAT.glob(pat)):
                d = (dst_lat / os.path.relpath(src, LAT)).resolve()
                d.parent.mkdir(parents=True, exist_ok=True)
                if src.is_dir():
                    shutil.copytree(src, d, ignore=shutil.ignore_patterns("_build", "*.pdf"))
                else:
                    shutil.copy2(src, d)
        # fill: the same edits a person makes after the final CAD
        for _ in range(3):
            code, out = run(root, "--no-pdf")
            if code == 0:
                break
            fill(dst_lat)
        code, out = run(root)
        print(f"[2] filled copy: exit {code}, {out.strip().splitlines()[-1]}")
        if code != 0:
            print(out)
        ok &= code == 0
        # negative controls on the filled copy
        stl = dst_lat / "stl/README.md"
        s0 = stl.read_text()
        stl.write_text("\n".join(ln for ln in s0.splitlines() if not ln.startswith("| GBG-SP-BT-r5c ")))
        code, out = run(root, "--no-pdf")
        hit = "GBG-SP-BT-r5c has no row" in out
        print(f"[3] filled copy minus the BT row in the STL list: exit {code}, caught: {hit}")
        ok &= code == 1 and hit
        stl.write_text(s0)
        img = dst_lat / "review/connect.png"
        img.rename(img.with_suffix(".bak"))
        code, out = run(root, "--no-pdf")
        hit = "image missing: review/connect.png" in out
        print(f"[4] filled copy minus review/connect.png: exit {code}, caught: {hit}")
        ok &= code == 1 and hit
        img.with_suffix(".bak").rename(img)
        sf = dst_lat / "release/src/safety.md"
        sf.write_text(sf.read_text() + "\n> TO FILL: a new open item\n")
        code, out = run(root, "--no-pdf")
        hit = "a new open item" in out
        print(f"[5] filled copy plus one TO FILL box: exit {code}, caught: {hit}")
        ok &= code == 1 and hit
    print("SELFTEST", "PASSED" if ok else "FAILED")
    return 0 if ok else 1


def fill(lat):
    """Self-test only: fill every TO FILL the check reports, in the copy."""
    import json
    code = subprocess.run([sys.executable, "-c", f"""
import json, sys; sys.path.insert(0, {str(lat / 'release')!r})
import build
p = build.Pack(); p.build_html(); p.checklist_html()
print(json.dumps([(k, d) for _, k, _, d in p.todo]))
"""], capture_output=True, text=True)
    todo = json.loads(code.stdout.strip().splitlines()[-1])
    toml = lat / "release/buildpack.toml"
    pg = lat / "PRINT_GUIDE.md"
    bom = lat / "viewer/review_r5c/BOM_r5c.md"
    for k, d in todo:
        if k == "confirm":
            t = toml.read_text()
            t = re.sub(rf'(id = "{re.escape(d)}"\ntitle = [^\n]*\nconfirmed = )false', r"\1true", t)
            toml.write_text(t)
        elif k == "meta":
            t = toml.read_text()
            toml.write_text(re.sub(rf'^({d}\s*=\s*)""', r'\1"selftest value"', t, flags=re.M))
        elif k == "image":
            p = (lat / d)
            p.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(lat / "../headrest/review/rod_cutting_gauge.png", p)
        elif k == "orient":
            t = pg.read_text()
            t = re.sub(r"(^\| Part \| Orientation[^\n]*\n\|[^\n]*\n)", rf"\1| {d} selftest | flat | none | selftest |\n", t,
                       count=1, flags=re.M)
            pg.write_text(t)
        elif k in ("flag", "owner-flag") and d:
            t = bom.read_text()
            t = re.sub(rf"(^\| {re.escape(d)} \|.*\| )([^|]*)( \|\s*$)", r"\1STOCK (selftest: was \2)\3", t, flags=re.M)
            bom.write_text(t)
    for f in list(lat.rglob("*.md")):
        t = f.read_text()
        t2 = re.sub(r"^> TO FILL:?", "> Filled by the selftest:", t, flags=re.M)
        t2 = re.sub(r"\[TO FILL:?\s*([^\]]*)\]", r"filled (\1)", t2)
        t2 = re.sub(r"\[(?:CHECK after final CAD|OWNER CONFIRM):?\s*([^\]]*)\]", r"checked (\1)", t2)
        if t2 != t:
            f.write_text(t2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="exit 1 if any TO FILL, missing image or STL-list gap remains")
    ap.add_argument("--strict-stl", action="store_true", help="with --check: also fail on STLs missing from stl/")
    ap.add_argument("--no-pdf", action="store_true", help="HTML only (fast; skips the one-page checklist test)")
    ap.add_argument("--png", action="store_true", help="also render pages 1-3 (and the checklist) to release/_build/*.png")
    ap.add_argument("--date", help="date printed on the cover (default today)")
    ap.add_argument("--selftest", action="store_true", help="prove the check (fail here, pass on a filled temp copy)")
    ap.add_argument("--tmp", default=None, help="temp dir parent for --selftest")
    a = ap.parse_args()
    sys.exit(selftest(a) if a.selftest else build(a))


if __name__ == "__main__":
    main()
