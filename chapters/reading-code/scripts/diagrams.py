"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import COLORS, Drawing

pic = Drawing(760, 330, "Three ways to say what belongs together",
              "The same decision three times: if the total is over 50, the cost is 0. In Go, curly brackets stand around the "
              "inner part. In Python, the inner part is indented. In Racket, parentheses stand around the whole and around "
              "each part. In all three drawings, the inner part is a box inside the box of the decision.")


def nest(x, y, w, h, color):
    fill, stroke = COLORS[color]
    pic.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')


def code(x, y, text):
    pic.raw(f'<text x="{x}" y="{y}" font-family="monospace" font-size="16" fill="#0f172a" xml:space="preserve">{text}</text>')


for x, name, sign in ((10, "Go", "brackets"), (262, "Python", "indentation"), (514, "Racket", "parentheses")):
    pic.text(x + 118, 30, name, bold=True)
    pic.text(x + 118, 52, sign, size=14, italic=True)
    nest(x, 70, 236, 180, "blue")
    nest(x + 44, 134, 176, 48, "yellow")
code(24, 112, "if total &gt; 50 {")
code(66, 164, "cost = 0")
code(24, 218, "}")
code(276, 112, "if total &gt; 50:")
code(318, 164, "cost = 0")
code(528, 112, "(when (&gt; total 50)")
code(570, 164, "(set! cost 0))")
pic.text(380, 284, "Blue: the decision. Yellow: what belongs to it.", size=15)
pic.text(380, 308, "In Python, the end is where the indentation goes back.", size=14, italic=True)
pic.save("blocks.svg")
