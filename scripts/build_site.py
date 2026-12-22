#!/usr/bin/env python3
"""Put the catalogue into the page.

What was looked up comes from data/catalog.json. The words come from the sources
in data/, so a corrected note shows on the page without a new lookup.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from seed import CATEGORIES, PATHS, ROLES, TOOLS  # noqa: E402
from web import KINDS, WEB  # noqa: E402

read = lambda name: json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
cat, ar, arw = read("catalog.json"), read("notes.ar.json"), read("notes-web.ar.json")
en = {t[0]: t[3] for t in TOOLS}
enw = {w[0]: w[3] for w in WEB}

# Each language is complete on its own: every entry has a note in both, no Latin
# word in an Arabic note and no Arabic letter in an English one.
arabic_letter = re.compile(r"[\u0600-\u06FF]")
latin_word = re.compile(r"[A-Za-z]{4,}")
faults = []
for name, note, note_ar in [(k, v, ar.get(k, "")) for k, v in en.items()] + \
                           [(k, v, arw.get(k, "")) for k, v in enw.items()]:
    if not note_ar:
        faults.append(f"{name}: no Arabic note")
    if latin_word.search(note_ar):
        faults.append(f"{name}: a Latin word in the Arabic note")
    if arabic_letter.search(note):
        faults.append(f"{name}: Arabic letters in the English note")
for name in sorted((set(ar) - set(en)) | (set(arw) - set(enw))):
    faults.append(f"{name}: an Arabic note with no entry")
if faults:
    print("Language check failed:", *faults, sep="\n  ", file=sys.stderr)
    sys.exit(1)

cat["roles"] = [{"id": r[0], "en": r[1], "ar": r[2], "enD": r[3], "arD": r[4]} for r in ROLES]
cat["categories"] = {k: {"en": v[0], "ar": v[1]} for k, v in CATEGORIES.items()}
cat["kinds"] = {k: {"en": v[0], "ar": v[1]} for k, v in KINDS.items()}
steps = {p["en"]: p["steps"] for p in cat["paths"]}
cat["paths"] = [{"en": p[0], "ar": p[1], "enD": p[2], "arD": p[3], "steps": steps.get(p[0], [])} for p in PATHS]
cat["tools"] = [dict(t, note=en[t["seed"]], noteAr=ar[t["seed"]]) for t in cat["tools"] if t["seed"] in en]
cat["sites"] = [dict(s, note=enw[s["requested"]], noteAr=arw[s["requested"]])
                for s in cat["sites"] if s["requested"] in enw]

template = (ROOT / "src" / "index.template.html").read_text(encoding="utf-8")
if "/*__CATALOG__*/null" not in template:
    print("the template has no place for the catalogue", file=sys.stderr)
    sys.exit(1)
out = ROOT / "index.html"
out.write_text(template.replace("/*__CATALOG__*/null", json.dumps(cat, ensure_ascii=False, separators=(",", ":"))),
               encoding="utf-8")
print(f"index.html {out.stat().st_size // 1024} KB, {len(cat['tools'])} tools and {len(cat['sites'])} sites")
