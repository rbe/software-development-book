"""Checks the order of the repository: the chapter list, the table of contents, the shape of the chapters,
images, sources, prompts, and that the German chapters match the English ones. Run with: make check"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"
PROMPTS = ROOT / "prompts" / "chapters"
# How a chapter starts, and what it ends with, in this order. A chapter without new terms leaves out that list.
START = {"en": ("Learning goal", "Prerequisites"), "de": ("Lernziel", "Voraussetzungen")}
ENDING = {"en": ["## Exercise", "## Summary", "### Review questions", "### New terms", "### What comes next", "## Sources {-}"],
          "de": ["## Übung", "## Zusammenfassung", "### Kontrollfragen", "### Neue Begriffe", "### Ausblick", "## Quellen {-}"]}
OPTIONAL = 3
# References in words. They must be links, [the next section](#its-heading) or [the last chapter](#chapter-label).
PLAIN = {"en": r"\b(?:chapters?|sections?|figures?) \d+|\bthe (?:last|next|previous) (?:section|chapter)\b|\bthe section (?:on|about|after|before)\b"
               r"|\b(?:a|the) (?:later|earlier) (?:section|chapter)\b",
         "de": r"\b(?:Kapitel|Kapiteln|Abschnitt|Abbildung) \d+|\b(?:letzte|nächste|vorige)[nrms]? (?:Kapitel|Abschnitt)\b"
               r"|\bAbschnitt (?:über|zu|nach|vor)\b|\bspätere[nrms]? (?:Kapitel|Abschnitt)\b"}

problems = []


def read(path):
    return path.read_text(encoding="utf-8")


def compare(what, expected, found):
    for name in sorted(expected - found):
        problems.append(f"{what}: {name} is missing")
    for name in sorted(found - expected):
        problems.append(f"{what}: {name} does not belong there")


def headings(text):
    """All headings outside code blocks."""
    return re.findall(r"^##+ .+", re.sub(r"^```.*?^```", "", text, flags=re.M | re.S), re.M)


def sections(text, language):
    """The headings of the sections before the exercise, without "## "."""
    names = [heading[3:] for heading in headings(text) if heading.startswith("## ")]
    ending = ENDING[language][0][3:]
    return names[:next((i for i, name in enumerate(names) if name.startswith(ending)), None)]


def title(section):
    """A heading without its label: "Value and reference {#references}" becomes "Value and reference"."""
    return section.split(" {")[0]


def section_label(section):
    """The label of a section: the given one, or the heading as pandoc turns it into an id."""
    given = re.search(r" \{#([^}\s]+)\}$", section)
    plain = re.sub(r"^[^a-z]+", "", re.sub(r"[^\w\s.-]", "", section.lower())).strip()
    return given[1] if given else re.sub(r"\s+", "-", plain)


def split_sources(text, language):
    body, _, sources = text.partition(f"\n{ENDING[language][-1]}\n")
    return body, sources


def citations(body):
    body = re.sub(r"^```.*?^```|`[^`\n]+`", "", body, flags=re.M | re.S)
    return {number for group in re.findall(r"\[(\d+(?:, \d+)*)\]", body) for number in group.split(", ")}


def check_shape(name, text, language):
    goal, needs = START[language]
    if not re.match(rf"# .+\n\n\*\*{goal}:\*\* .+\n\n\*\*{needs}:\*\* ", text):
        problems.append(f"{name}: must start with title, {goal} and {needs}")
    wanted = ENDING[language]
    ending = [start for heading in headings(text) for start in wanted if heading.startswith(start)]
    if ending not in (wanted, wanted[:OPTIONAL] + wanted[OPTIONAL + 1:]):
        problems.append(f"{name}: the ending must be {', '.join(wanted)}")
    for section in sections(text, language) if language == "de" else []:
        if not re.search(r" \{#[a-z][a-z0-9-]*\}$", section):
            problems.append(f"{name}: a section needs its English label, ## Titel {{#english-label}}: {section}")


def check_sources(name, text, language):
    body, sources = split_sources(text, language)
    listed = re.findall(r"^(\d+)\. ", sources, re.M)
    if listed != [str(number) for number in range(1, len(listed) + 1)]:
        problems.append(f"{name}: the sources are not numbered in order")
    compare(f"{name}, sources cited in the text", set(listed), citations(body))


def check_marks(name, text):
    """Every command names its operating systems, so that the book can print them at the side."""
    for first in re.findall(r"^```(?!text)[^\s`].*", text, re.M):
        if first.startswith("```console") and not re.fullmatch(r"```console \{os=(all|Linux|macOS|Windows|\"[^\"]+\")\}", first):
            problems.append(f"{name}: the systems are missing, as in ```console {{os=\"Linux, macOS\"}}: {first}")
        elif not first.startswith("```console") and not re.fullmatch(r"```[a-z]+(?: \{file=[\w./-]+\})?", first):
            problems.append(f"{name}: a program names its file as in ```python {{file=aimee.py}}: {first}")


def check_links(name, label, text, language, order, known):
    """Nothing refers to another place in plain text: labels, links and exercise parts have a target,
    and "the next section" or "the last chapter" is a link. tools/book.lua turns labels into links."""
    body = split_sources(text, language)[0]
    body = re.sub(r"^ *```.*?^ *```|`[^`\n]+`", "", body, flags=re.M | re.S)
    names = headings(text)
    own = {section_label(heading.lstrip("# ")) for heading in names}
    for target in re.findall(r"(?<![\w@])@([a-z][a-z0-9-]*)", body):
        if target not in known:
            problems.append(f"{name}: unknown label @{target}")
    for words, target in re.findall(r"\[([^\]]+)\]\(#([^)]+)\)", body):
        chapter = target.removeprefix("chapter-")
        if target not in own and not (target.startswith("chapter-") and chapter in order):
            problems.append(f"{name}: no heading for the link [{words}](#{target})")
        step = {"last chapter": -1, "chapter before": -1, "next chapter": 1}.get(words.lower().removeprefix("the "))
        if step and order.index(chapter) != order.index(label) + step:
            problems.append(f"{name}: [{words}] leads to {chapter}, which is not that chapter any more")
    parts = set(re.findall(r"^(?:### |\*\*)(?:Part|Teil) ([A-H])\b", body, re.M))
    for part in re.findall(r"\b(?:[Pp]art|Teil) ([A-H])\b", body):
        if part not in parts:
            problems.append(f"{name}: the exercise has no part {part}")
    for paragraph in re.split(r"\n\s*\n", body):
        if re.search(r"Security Book|Sicherheitsbuch", paragraph) and "/security-book" not in paragraph:
            problems.append(f"{name}: the Security Book without a link: {paragraph.strip()[:70]}")
    plain = re.sub(r"\[[^\]]*\]\([^)]*\)|^#+ .*", "", body, flags=re.M)
    for found in re.findall(PLAIN[language], plain, re.I):
        problems.append(f"{name}: only text, make it a link: {found}")


def check_code(label, text):
    """A block with {file=NAME} is an exact excerpt of code/NAME, whole lines in one piece."""
    folder = CHAPTERS / label / "code"
    for name, piece in re.findall(r"^```[a-z]+ \{file=([\w./-]+)\}\n(.*?)^```$", text, re.M | re.S):
        if not (folder / name).is_file():
            problems.append(f"{label}: code/{name} is missing")
        elif "\n" + piece not in "\n" + read(folder / name):
            problems.append(f"{label}: this piece differs from code/{name}: {piece.strip().splitlines()[0]}")
    if folder.is_dir() and not (folder / "test.py").is_file():
        problems.append(f"{label}: code/test.py is missing")


def check_ignored(names):
    """What Git ignores in one state of Aimee, it ignores in all later ones: the reader copies a new state over
    the old one, and the files from earlier experiments are still there. No line stands there twice."""
    earlier = {}
    for label in names:
        path = CHAPTERS / label / "code" / ".gitignore"
        lines = [line for line in read(path).splitlines() if line and line[0] != "#"] if path.is_file() else []
        if "/notes/" not in lines:  # no state of Aimee
            continue
        for line in sorted({line for line in lines if lines.count(line) > 1}):
            problems.append(f"{label}: code/.gitignore has {line} twice")
        for line, first in earlier.items():
            if line not in lines:
                problems.append(f"{label}: code/.gitignore lacks {line}, which {first} has")
        earlier |= {line: label for line in lines if line not in earlier}


def check_images(label, text, language):
    """The English text shows every image.svg, the German one every image.de.svg."""
    files = {path.name for path in (CHAPTERS / label / "images").glob("*")}
    files = {name for name in files if (".de." in name) == (language == "de")}
    compare(f"{label} ({language}), images", set(re.findall(r"\]\(\.\./images/([^)]+)\)", text)), files)


def check_prompt(label, text):
    """The prompt has the chapter's learning goal, prerequisites and sources word for word,
    and its outline names the sections of the chapter in the same order."""
    prompt = " ".join(read(PROMPTS / f"{label}.md").split())
    for name in START["en"]:
        wanted = re.search(rf"^\*\*{name}:\*\* (.+)", text, re.M)[1]
        if f"**{name}:** {' '.join(wanted.split())}" not in prompt:
            problems.append(f"{label}: **{name}** in prompts/chapters/{label}.md differs from the chapter")
    for source in re.findall(r"^\d+\. (.+)", split_sources(text, "en")[1], re.M):
        if f"- {' '.join(source.split())}" not in prompt:
            problems.append(f"{label}: source missing in prompts/chapters/{label}.md: {source[:60]}")
    wanted = [title(section) for section in sections(text, "en")]
    outline = [line for line in re.findall(r"^- (.+)", read(PROMPTS / f"{label}.md"), re.M) if line in wanted]
    if outline != wanted:
        problems.append(f"{label}: the outline in prompts/chapters/{label}.md differs from the chapter")


def check_translation(label, english, german):
    """Same sections, code and citations. Only blocks marked as "text" may be translated."""
    if [section_label(name) for name in sections(english, "en")] != [section_label(name) for name in sections(german, "de")]:
        problems.append(f"{label}: the German sections differ from the English ones. "
                        "A German heading names the English label: ## Titel {#english-label}")
    code = [[block for block in re.findall(r"^```.*?^```", text, re.M | re.S) if not block.startswith("```text")]
            for text in (english, german)]
    if code[0] != code[1]:
        problems.append(f"{label}: the code in the German chapter differs from the English one")
    if citations(split_sources(english, "en")[0]) != citations(split_sources(german, "de")[0]):
        problems.append(f"{label}: the German chapter cites other sources than the English one")


def read_contents():
    """Return the parts of CONTENTS.md as in order.txt, and its chapters: label, both titles, sections."""
    parts, chapters = [], []
    for block in re.split(r"^(?=##+ )", read(ROOT / "CONTENTS.md"), flags=re.M)[1:]:
        heading, _, rest = block.partition("\n")
        if heading.startswith("## "):
            german = re.search(r"^\*(.+)\*$", rest, re.M)
            if german:
                parts.append(f"# {heading[3:]} | {german[1]}")
        else:
            names = re.search(r"^`([a-z0-9-]+)`, German: (.+)$", rest, re.M)
            if not names:
                sys.exit(f"CONTENTS.md: label and German title missing: {heading}")
            chapters.append((names[1], heading[4:], names[2], re.findall(r"^- (.+)$", rest, re.M)))
    return parts, chapters


def check_plan(plan):
    """Every label in the plan exists, prerequisites come earlier, and one chapter explains each concept."""
    entries = re.findall(r"^- File: chapters/([a-z0-9-]+)/(.*?)(?=^### |^\*\*|\Z)", plan, re.M | re.S)
    names = [label for label, _ in entries]
    for label in sorted(set(re.findall(r"@([a-z][a-z0-9-]*)", plan)) - set(names)):
        problems.append(f"plan.md: unknown label @{label}")
    explained = {}
    for number, (label, entry) in enumerate(entries):
        needs = re.search(r"^- Prerequisites: (.+)", entry, re.M)
        for need in re.findall(r"@([a-z0-9-]+)", needs[1] if needs else ""):
            if need not in names[:number]:
                problems.append(f"plan.md: {label} needs {need}, which comes later")
        concepts = re.search(r"^- Concepts: (?!no )(.+)", entry, re.M)
        for concept in re.split(r", (?![^(]*\))", concepts[1]) if concepts else []:
            if concept in explained:
                problems.append(f"plan.md: {concept} is explained in {explained[concept]} and {label}")
            explained[concept] = label


def check_topics(plan, names):
    """Every chapter stands in the plan's table of required items and under "Topics" in the README."""
    items = plan.partition("\n## 2. ")[2].partition("\n## 3. ")[0]
    topics = read(ROOT / "README.md").partition("\n## Topics\n")[2].partition("\n## ")[0]
    chapters = re.findall(r"^\|.*\| (.+) \|$|^Terms .*(`glossary`)", topics, re.M)
    compare("plan.md, required items", set(names), set(re.findall(r"@([a-z][a-z0-9-]*)", items)))
    compare("README.md, topics", set(names), set(re.findall(r"`([a-z][a-z0-9-]*)`", str(chapters))))


def check_contents(order_parts, written):
    """CONTENTS.md, the plan and order.txt agree, and so do the titles and sections of the written chapters."""
    parts, chapters = read_contents()
    plan = read(ROOT / "prompts" / "plan.md")
    check_plan(plan)
    check_topics(plan, written)
    if parts != order_parts:
        problems.append("CONTENTS.md: the parts differ from chapters/order.txt")
    planned = re.findall(r"^### (.+)\n- File: chapters/([a-z0-9-]+)/", plan, re.M)
    if planned != [(f"{english} ({german})", label) for label, english, german, _ in chapters]:
        problems.append("CONTENTS.md: the chapters differ from prompts/plan.md, in name, title or order")
    if [chapter[0] for chapter in chapters if chapter[0] in written] != written:
        problems.append("CONTENTS.md: the chapters stand in another order than in chapters/order.txt, or one is missing")
    for label, english, german, names in chapters:
        for language, expected, suffix in (("en", english, ""), ("de", german, ".de")):
            path = CHAPTERS / label / "content" / f"{label}{suffix}.md"
            if label not in written or not path.exists():
                continue
            if read(path).partition("\n")[0] != f"# {expected}":
                problems.append(f"{path.name}: the title differs from CONTENTS.md")
            if language == "en" and [title(name) for name in sections(read(path), "en")] != names:
                problems.append(f"{path.name}: the sections differ from CONTENTS.md")


lines = [line for line in read(CHAPTERS / "order.txt").splitlines() if line]
labels = [line for line in lines if not line.startswith("# ")]
for name in labels:
    if not re.fullmatch(r"[a-z][a-z0-9-]*", name):
        problems.append(f"order.txt: not a label: {name!r}")
for line in lines:
    if line.startswith("# ") and not re.fullmatch(r"# Part [IVX]+: .+ \| Teil [IVX]+: .+", line):
        problems.append(f"order.txt: a part needs both titles: {line!r}")
compare("chapters/", set(labels), {path.name for path in CHAPTERS.iterdir() if path.is_dir()})
compare("prompts/chapters/", set(labels) - {"glossary"}, {path.stem for path in PROMPTS.glob("*.md")})

if not problems:
    import translation

    known = set(labels) | {path.name.split(".")[0] for path in CHAPTERS.glob("*/images/*.svg")}
    for name in labels:
        known |= {section_label(section) for section in sections(read(CHAPTERS / name / "content" / f"{name}.md"), "en")}
    check_contents([line for line in lines if line.startswith("# ")], labels)
    check_ignored(labels)
    for name in labels:
        chapter = read(CHAPTERS / name / "content" / f"{name}.md")
        check_images(name, chapter, "en")
        check_links(name, name, chapter, "en", labels, known)
        if name == "glossary":
            continue
        check_shape(name, chapter, "en")
        check_marks(name, chapter)
        check_code(name, chapter)
        check_sources(name, chapter, "en")
        check_prompt(name, chapter)
        translated = CHAPTERS / name / "content" / f"{name}.de.md"
        if translated.exists():
            german = read(translated)
            check_images(name, german, "de")
            check_links(f"{name} (de)", name, german, "de", labels, known)
            check_shape(f"{name} (de)", german, "de")
            check_sources(f"{name} (de)", german, "de")
            if translation.state(name)[0] == "current":  # one that is behind may differ
                check_translation(name, chapter, german)
if problems:
    sys.exit("\n".join(problems))
print(f"{len(labels)} chapters are in order")
translation.report()
