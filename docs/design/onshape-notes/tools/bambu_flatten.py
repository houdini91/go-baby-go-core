#!/usr/bin/env python3
"""Flatten Bambu Studio presets (resolve the 'inherits' chain) so the CLI can slice headlessly.
usage: bambu_flatten.py <kind:machine|process|filament> <preset name> <out.json>"""
import json, sys, os, glob, subprocess
loc = subprocess.check_output(["flatpak", "info", "--show-location", "com.bambulab.BambuStudio"], text=True).strip()
SYS = os.path.join(loc, "files/share/BambuStudio/profiles/BBL")
USER = os.path.expanduser("<bambu-studio-config>/config/BambuStudio/user")
def find(kind, name):
    for root in (os.path.join(USER, "*", kind, "**"), os.path.join(SYS, kind, "**")):
        for p in glob.glob(os.path.join(root, name + ".json"), recursive=True):
            return p
    raise SystemExit(f"preset not found: {kind}/{name}")
def load(kind, name):
    d = json.load(open(find(kind, name)))
    parent = d.get("inherits")
    base = load(kind, parent) if parent else {}
    base.update(d)
    return base
kind, name, out = sys.argv[1:4]
d = load(kind, name)
d.pop("inherits", None)
d["from"] = "User"
d["is_custom_defined"] = "1"
d["name"] = name
d.setdefault("version", "2.6.0.0")
json.dump(d, open(out, "w"), indent=1)
print(out, len(d), "keys")
