#!/usr/bin/env python3
"""Cake photos for the Sugar: Cakes by Alanna site.

  python3 tools/photos.py add     bring in every photo in photos/incoming/
  python3 tools/photos.py build   rebuild cakes.js from the lists (also checks them)

The lists, both editable in Numbers, Excel or Google Sheets (keep them as CSV):
  photos/cakes.csv    one row per cake, in the order they were added
      file         photo name in photos/originals/ (no extension); don't change
      date         day the photo was taken (from the camera; blank if unknown)
      featured     "yes" = shown first, in this file's order
      groups       filter keys from filters.csv, separated by spaces (blank = All only)
      description  what the cake is, for people who can't see it; a cake with
                   no description stays off the site until it has one
      looks_like   only for the opening ("That's not an owl."): "an owl"
  photos/filters.csv  key,label: one row per filter button, in button order

Gallery order: featured cakes first, then newest photo first, then undated.
"""
import csv, hashlib, html, json, os, re, shutil, subprocess, sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, "photos", *a)
CAKES, FILTERS = P("cakes.csv"), P("filters.csv")
COLS = ["file", "date", "featured", "groups", "description", "looks_like"]
TYPES = (".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp")
SIZES = {"lg": 1600, "sm": 640}

def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_cakes(rows):
    with open(CAKES, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS); w.writeheader()
        for r in rows: w.writerow({c: (r.get(c) or "").strip() for c in COLS})

def original(stem):
    if not os.path.isdir(P("originals")): return None
    for n in os.listdir(P("originals")):
        if os.path.splitext(n)[0] == stem: return P("originals", n)

def taken(path):
    """Camera date as YYYY-MM-DD, or "" when the photo has none."""
    out = subprocess.run(["magick", "identify", "-format", "%[EXIF:DateTimeOriginal]", path + "[0]"],
                         capture_output=True, text=True).stdout.strip()
    m = re.match(r"(\d{4}):(\d\d):(\d\d)", out)
    return "-".join(m.groups()) if m else ""

def web_copies(path, stem, force=False):
    """Upright WebP copies with all camera data (phone, location) removed."""
    png = path.lower().endswith(".png")
    for d, px in SIZES.items():
        out = P("web", d, stem + ".webp")
        if os.path.exists(out) and not force: continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        q = ["-define", "webp:lossless=true"] if png else ["-quality", "80"]
        subprocess.run(["magick", path + "[0]", "-auto-orient", "-resize", f"{px}x{px}>", "-strip", *q, out], check=True)

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def add():
    inbox = P("incoming"); os.makedirs(inbox, exist_ok=True)
    rows = read(CAKES)
    os.makedirs(P("originals"), exist_ok=True)
    known = {sha(P("originals", n)): n for n in os.listdir(P("originals"))}
    new, skipped = [], []
    for n in sorted(os.listdir(inbox)):
        src = os.path.join(inbox, n)
        if not os.path.isfile(src) or n.startswith("."): continue
        if not n.lower().endswith(TYPES):
            skipped.append(f"{n}: not a photo type this handles ({', '.join(TYPES)})"); continue
        h = sha(src)
        if h in known:
            skipped.append(f"{n}: already here as {known[h]}"); continue
        date = taken(src)
        stem = f"{date or 'undated'}-{h[:8]}"
        dst = P("originals", stem + os.path.splitext(n)[1].lower().replace(".jpeg", ".jpg"))
        shutil.move(src, dst); known[h] = os.path.basename(dst)
        web_copies(dst, stem)
        rows.append({"file": stem, "date": date}); new.append((stem, n))
    write_cakes(rows)
    if skipped:
        os.makedirs(os.path.join(inbox, "skipped"), exist_ok=True)
        for s in skipped:
            n = s.split(":")[0]
            if os.path.exists(os.path.join(inbox, n)): shutil.move(os.path.join(inbox, n), os.path.join(inbox, "skipped", n))
    sheet(new)
    print(f"Added {len(new)} photo(s); {len(skipped)} left in photos/incoming/skipped/.")
    for s in skipped: print("  skipped", s)
    if new: print("They stay off the site until they have a description: see photos/new-photos.html.")
    build()

def sheet(new):
    """A page of the photos just added, to write their descriptions and groups from."""
    cards = "".join(f'<figure><img src="web/sm/{s}.webp"><figcaption>{s}<br><small>was {html.escape(n)}</small></figcaption></figure>' for s, n in new)
    page = ('<!DOCTYPE html><meta charset="utf-8"><title>New photos</title><style>body{margin:16px;background:#111;color:#eee;font:13px system-ui}'
            'main{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}figure{margin:0}'
            'img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:8px}</style>'
            f'<h1>{len(new)} new photo(s), {datetime.now():%Y-%m-%d %H:%M}</h1><main>{cards}</main>')
    open(P("new-photos.html"), "w", encoding="utf-8").write(page)

def build():
    rows, filters = read(CAKES), read(FILTERS)
    keys = {f["key"] for f in filters}
    problems, waiting, seen, out = [], [], set(), []
    for i, r in enumerate(rows, 2):
        s = (r.get("file") or "").strip()
        if not s: problems.append(f"row {i}: no file name"); continue
        if s in seen: problems.append(f"row {i}: {s} is listed twice")
        seen.add(s)
        o = original(s)
        # BEFORE: a missing original was a PROBLEM. WHY: originals stay out of git (size, camera
        # location data), so a fresh checkout has only the web copies (2026-12-20). NOW: web copies are enough.
        have_web = all(os.path.exists(P("web", d, s + ".webp")) for d in SIZES)
        if o: web_copies(o, s)
        elif not have_web: problems.append(f"row {i}: no photo called {s} in photos/originals or photos/web"); continue
        groups = (r.get("groups") or "").split()
        bad = [g for g in groups if g not in keys]
        if bad: problems.append(f"row {i}: {s}: unknown group(s) {' '.join(bad)} (filters.csv has {' '.join(sorted(keys))})")
        if not (r.get("description") or "").strip(): waiting.append(s); continue
        out.append({"id": s, "date": (r.get("date") or "").strip(), "featured": (r.get("featured") or "").strip().lower() == "yes",
                    "groups": [g for g in groups if g in keys], "alt": r["description"].strip(),
                    **({"not": r["looks_like"].strip()} if (r.get("looks_like") or "").strip() else {}), "_row": i})
    feat = [c for c in out if c["featured"]]
    rest = [c for c in out if not c["featured"]]
    dated = sorted((c for c in rest if c["date"]), key=lambda c: c["date"], reverse=True)
    undated = [c for c in rest if not c["date"]]
    order = [{k: v for k, v in c.items() if k not in ("_row", "featured", "date")} for c in feat + dated + undated]
    js = ("/* MADE BY tools/photos.py FROM photos/cakes.csv AND photos/filters.csv: DON'T EDIT HERE,\n"
          "   edit those lists and run:  python3 tools/photos.py build */\n"
          f"const FILTERS = {json.dumps([[f['key'], f['label']] for f in filters], ensure_ascii=False)};\n"
          "const CAKES = [\n" + ",\n".join(json.dumps(c, ensure_ascii=False) for c in order) + "\n];\n")
    open(os.path.join(ROOT, "cakes.js"), "w", encoding="utf-8").write(js)
    print(f"cakes.js: {len(order)} cakes on the site ({len(feat)} featured), {len(filters)} filters.")
    if waiting: print(f"{len(waiting)} photo(s) waiting for a description, so not on the site yet.")
    for p in problems: print("PROBLEM", p)
    return not problems

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "add": add()
    elif cmd == "build": sys.exit(0 if build() else 1)
    else: print(__doc__)
