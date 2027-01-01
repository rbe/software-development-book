"""Generates the repository with the programs of the book: make code, and make export to bring it into a clone

Each chapter keeps its programs in chapters/LABEL/code/. Together with the collection of notes and
the files in tools/examples/, they become build/code, the content of the repository
software-development-examples.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build" / "code"
LEFTOVERS = shutil.ignore_patterns("__pycache__", "target", "bin", ".venv", ".pytest_cache", ".mypy_cache")

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(ROOT / "tools" / "examples", OUT)
shutil.copytree(ROOT / "collection", OUT / "collection")

rows = ["| Folder | Chapter | How to start |", "|---|---|---|"]
for label in re.findall(r"^[a-z][a-z-]*$", (ROOT / "chapters" / "order.txt").read_text(encoding="utf-8"), re.M):
    code = ROOT / "chapters" / label / "code"
    if not code.is_dir():
        continue
    shutil.copytree(code, OUT / label, ignore=LEFTOVERS)
    title = re.search(r"^# (.+?)(?: \{.*)?$", (code.parent / "content" / f"{label}.md").read_text(encoding="utf-8"), re.M)[1]
    # The first line of test.py says how to start the programs: """...: python3 aimee.py"""
    start = re.match(r'"""(.+?)"""', (code / "test.py").read_text(encoding="utf-8"), re.S)[1].splitlines()[0]
    rows.append(f"| [`{label}`]({label}) | {title} | {start} |")
    print(label)

readme = OUT / "README.md"
readme.write_text(readme.read_text(encoding="utf-8").replace("<!-- chapters -->", "\n".join(rows)), encoding="utf-8")
