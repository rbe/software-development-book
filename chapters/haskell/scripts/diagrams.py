"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 330, "Which parts of an infinite list exist",
              "The list squares at three moments, each as a row of nine cells. After the definition, no cell is computed. "
              "After take 5, the first five cells hold 1, 4, 9, 16 and 25. After takeWhile below 50, there are three more: 36, 49 and 64. "
              "The 64 had to be computed to see that it is too big. The ninth cell and all others are still open.")
values = [1, 4, 9, 16, 25, 36, 49, 64, 81]
for row, (title, old, new) in enumerate([("squares = map (^ 2) [1 ..]", 0, 0), ("take 5 squares", 0, 5), ("takeWhile (< 50) squares", 5, 8)]):
    y = 20 + row * 92
    pic.text(20, y + 12, title, bold=True, anchor="start")
    for i, value in enumerate(values):
        text, color = ("?", "gray") if i >= new else (str(value), "green" if i < old else "yellow")
        if value == 64 and i < new:
            color = "red"
        pic.box(20 + i * 72, y + 24, 62, 42, text, color, dashed=i >= new)
    pic.text(690, y + 51, "...", bold=True)
for x, color, text in [(20, "yellow", "computed now"), (185, "green", "already there"), (350, "red", "computed, not wanted"), (560, "gray", "not computed")]:
    pic.box(x, 300, 18, 18, "", color, dashed=color == "gray", rx=3)
    pic.text(x + 26, 314, text, size=14, anchor="start")
pic.save("lazy-evaluation.svg")
