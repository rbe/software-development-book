"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import COLORS, Drawing

pic = Drawing(760, 330, "The way through a loop",
              "saving.py: before the loop, months and saved are set to 0. Then comes the question: saved less than price? "
              "If true, saved grows by monthly and months by 1, and the way leads back to the question. "
              "If false, the way leads out of the loop to the output.")

pic.raw('<rect x="222" y="10" width="316" height="310" rx="7" fill="#f1f5f9"/>')
pic.text(238, 34, "the loop", bold=True, anchor="start")
pic.box(14, 78, 160, 84, ["Before", "months = 0", "saved = 0"], "blue")
fill, stroke = COLORS["yellow"]
pic.raw(f'<polygon points="380,52 500,120 380,188 260,120" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
pic.text(380, 126, "saved < price?", bold=True, size=16)
pic.box(294, 226, 172, 78, ["One round", "saved += monthly", "months += 1"], "blue")
pic.box(588, 78, 158, 84, ["After", 'print("Months:",', "months)"], "green")
pic.line((174, 120), (258, 120))
pic.line((380, 188), (380, 224))
pic.text(392, 212, "True", anchor="start", italic=True)
pic.line((294, 265), (242, 265), (242, 150), (311, 150))
pic.text(250, 212, "back", anchor="start", italic=True)
pic.line((500, 120), (586, 120))
pic.text(562, 108, "False", italic=True)
pic.save("loop.svg")
