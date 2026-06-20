#!/usr/bin/env python3
"""Integrity check for THE GRID: wikilink resolution, YAML frontmatter, one level tag."""
import re, pathlib, sys
try:
    import yaml
except ImportError:
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pyyaml", "--break-system-packages"])
    import yaml

root = pathlib.Path("content")
if not root.is_dir():
    print("ERROR: run from repo root (no content/ here)"); sys.exit(2)

mdfiles = sorted(root.rglob("*.md"))
targets = set()
for f in mdfiles:
    rel = f.relative_to(root).with_suffix("").as_posix()
    targets.add(rel)
    if f.name == "index.md":
        targets.add(f.parent.relative_to(root).as_posix())

wikilink = re.compile(r"\[\[([^\]\|#]+)(?:#[^\]\|]+)?(?:\|[^\]]+)?\]\]")
fm_re = re.compile(r"^---\n(.*?)\n---\n", re.S)
level_re = re.compile(r"^level/\d-")

problems, links = [], 0
for f in mdfiles:
    rel = f.relative_to(root)
    txt = f.read_text()
    m = fm_re.match(txt)
    if not m:
        problems.append(f"{rel}: no frontmatter"); continue
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except Exception as e:
        problems.append(f"{rel}: YAML error: {e}"); continue
    tags = meta.get("tags") or []
    if isinstance(tags, str): tags = [tags]
    lvl = [t for t in tags if isinstance(t, str) and level_re.match(t)]
    is_index = ("index" in tags) or ("meta" in tags) or (f.name == "index.md")
    if not is_index and len(lvl) != 1:
        problems.append(f"{rel}: expected exactly 1 level/* tag, found {lvl}")
    for mt in wikilink.finditer(txt):
        links += 1
        tgt = mt.group(1).strip()
        if tgt not in targets:
            problems.append(f"{rel}: unresolved wikilink -> [[{tgt}]]")

print(f"files: {len(mdfiles)}   wikilinks: {links}")
if problems:
    print("\nPROBLEMS:")
    for p in problems: print("  -", p)
    sys.exit(1)
print("OK — links resolve, frontmatter valid, level tags consistent.")
