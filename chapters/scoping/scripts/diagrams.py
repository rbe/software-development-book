"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 400, "One finished layer, or a thin slice through all layers",
              "Two pictures of the same five layers: page, service, search, model, notes. On the left, only the layer "
              "search is finished, from edge to edge, and no question gets an answer. On the right, a thin slice goes "
              "through all five layers, and one kind of question gets an answer. Two dashed slices beside it come later.")

rows = ["Page", "Service", "Search", "Model", "Notes"]
top, high, step = 74, 38, 48

pic.text(225, 34, "One layer at a time", bold=True)
pic.text(585, 34, "A thin slice first", bold=True)
for i, name in enumerate(rows):
    y = top + i * step
    pic.text(82, y + 24, name, anchor="end")
    if name == "Search":
        pic.box(95, y, 260, high, ["finished, with everything"], "yellow")
    else:
        pic.box(95, y, 260, high, [""], "gray")
    pic.box(455, y, 260, high, [""], "gray")

bottom = top + 4 * step + high
pic.raw(f'<rect x="467" y="{top - 8}" width="60" height="{bottom - top + 16}" rx="7" fill="#e3f1e5" stroke="#2f6b3a" stroke-width="2"/>')
for x in (551, 635):
    pic.raw(f'<rect x="{x}" y="{top - 8}" width="60" height="{bottom - top + 16}" rx="7" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="6 5"/>')
pic.text(497, 188, "first", bold=True)
pic.text(581, 188, "later")
pic.text(665, 188, "later")

pic.text(225, 344, "After five evenings:", bold=True)
pic.text(225, 368, "a very good search, and no answer")
pic.text(585, 344, "After five evenings:", bold=True)
pic.text(585, 368, "one kind of question gets an answer")
pic.save("first-cut.svg")
