"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 500, "A query as text, as tokens and as a tree",
              "Top: the text terrace and not winter since:2026-05. The lexer turns it into six tokens: word terrace, and, not, word winter, since 2026-05, end. "
              "The parser turns them into a tree. Its top is an and. The left child is another and, with terrace on the left and not on the right, "
              "and winter below the not. The right child of the top is since:2026-05.")
pic.text(20, 40, "Text", bold=True, anchor="start")
pic.box(130, 14, 600, 42, "terrace and not winter since:2026-05", "gray", bold=0, size=16)
pic.line((430, 58), (430, 97))
pic.text(445, 84, "lexer", size=14, italic=True, anchor="start")
pic.text(20, 130, "Tokens", bold=True, anchor="start")
TOKENS = [("word", "terrace", 1), ("and", "and", 9), ("not", "not", 13), ("word", "winter", 17), ("since", "2026-05", 24), ("end", "", 37)]
for number, (kind, text, position) in enumerate(TOKENS):
    x = 130 + number * 101
    pic.box(x, 100, 95, 50, [kind, text] if text else kind, "yellow", size=14)
    pic.text(x + 47, 168, f"at {position}", size=13)
pic.line((430, 180), (430, 217))
pic.text(445, 204, "parser", size=14, italic=True, anchor="start")
pic.text(20, 246, "Tree", bold=True, anchor="start")
for start, finish in [((430, 260), (290, 294)), ((430, 260), (590, 294)), ((290, 336), (190, 370)), ((290, 336), (390, 370)), ((390, 412), (390, 443))]:
    pic.line(start, finish)
for x, y, text, color in [(430, 220, "and", "blue"), (290, 296, "and", "blue"), (590, 296, "since:2026-05", "green"),
                          (190, 372, "terrace", "green"), (390, 372, "not", "blue"), (390, 446, "winter", "green")]:
    pic.box(x - 70, y, 140, 40, text, color)
pic.save("syntax-tree.svg")
