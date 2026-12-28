"""Collects the programs of the book from the English chapters: make code

A program carries the name of its file: ```go {file=aimee.go}. Several pieces with the same name
belong to one file, in their order and with an empty line between them. The result is
build/code/LABEL/FILE, the content of the repository art-of-coding-examples.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build" / "code"

shutil.rmtree(OUT, ignore_errors=True)
for chapter in sorted((ROOT / "chapters").glob("*/content/*.md")):
    if chapter.name.endswith(".de.md"):
        continue
    files = {}
    text = chapter.read_text(encoding="utf-8")
    for name, piece in re.findall(r"^```\w+ \{file=([\w./-]+)\}\n(.*?)^```$", text, re.M | re.S):
        files.setdefault(name, []).append(piece)
    for name, pieces in files.items():
        path = OUT / chapter.stem / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(pieces), encoding="utf-8")
        print(path.relative_to(ROOT))
