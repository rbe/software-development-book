"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

COLUMNS = {"procedural": 150, "object-oriented": 302, "functional": 454, "logic, queries": 606}
ROWS = [("C", ["built", "", "", ""]),
        ("Go", ["built", "possible", "possible", ""]),
        ("Rust", ["built", "possible", "built", ""]),
        ("Python", ["built", "built", "possible", ""]),
        ("Smalltalk", ["", "built", "possible", ""]),
        ("Haskell", ["", "", "built", ""]),
        ("SQL, Prolog", ["", "", "", "built"])]
WORDS = {"built": ("built for it", "green"), "possible": ("possible", "yellow")}

pic = Drawing(760, 446, "The programming styles as a family",
              "Two branches: imperative with procedural and object-oriented, declarative with functional, logic and queries. "
              "Below, for seven rows of languages, which styles they are built for and which are possible. "
              "C: procedural. Go: procedural, the next two possible. Rust: procedural and functional, object-oriented possible. "
              "Python: procedural and object-oriented, functional possible. Smalltalk: object-oriented, functional possible. "
              "Haskell: functional. SQL and Prolog: logic and queries.")
pic.box(150, 10, 296, 56, ["Imperative", "say how, step by step"], "blue")
pic.box(454, 10, 296, 56, ["Declarative", "say what you want"], "blue")
for name, x in COLUMNS.items():
    pic.line((x + 72, 66), (x + 72, 90))
    pic.box(x, 92, 144, 38, [name], "white", size=14)
for row, (language, uses) in enumerate(ROWS):
    y = 146 + row * 42
    pic.raw(f'<rect x="10" y="{y}" width="740" height="36" rx="7" fill="#f1f5f9"/>')
    pic.text(22, y + 24, language, bold=True, anchor="start")
    for use, x in zip(uses, COLUMNS.values()):
        if use:
            word, color = WORDS[use]
            pic.box(x, y + 3, 144, 30, [word], color, bold=0, size=14)
pic.save("styles.svg")
