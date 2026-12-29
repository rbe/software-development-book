"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 400, "A syntax tree and a Racket expression have the same shape",
              "Left: the tree of the query terrace and not winter since:2026-05. Its nodes are numbered: 1 is the and at the top, 2 the and below it on the left, "
              "3 the not, 4 since. The words terrace, winter and 2026-05 are the leaves. "
              "Right: the expression (and (and terrace (not winter)) (since 2026-05)), drawn as boxes inside boxes. "
              "Each box is one pair of parentheses and has the number of its node.")
pic.text(170, 30, "The tree", bold=True, size=16)
pic.text(570, 30, "The parentheses", bold=True, size=16)
for start, finish in [((210, 90), (120, 135)), ((210, 90), (290, 135)), ((120, 177), (60, 222)), ((120, 177), (180, 222)),
                      ((290, 177), (290, 222)), ((180, 264), (180, 309))]:
    pic.line(start, finish)
for x, y, text, color in [(210, 50, "1  and", "blue"), (120, 137, "2  and", "yellow"), (290, 137, "4  since", "green"),
                          (60, 224, "terrace", "gray"), (180, 224, "3  not", "red"), (290, 224, "2026-05", "gray"), (180, 311, "winter", "gray")]:
    pic.box(x - 48, y, 96, 40, text, color, bold=0 if color == "gray" else 1)
pic.box(400, 50, 340, 300, "", "blue")
pic.text(416, 80, "1  (and", bold=True, size=16, anchor="start")
pic.box(425, 95, 290, 150, "", "yellow")
pic.text(441, 125, "2  (and", bold=True, size=16, anchor="start")
pic.text(465, 155, "terrace", size=16, anchor="start")
pic.box(455, 175, 220, 46, "", "red")
pic.text(471, 204, "3  (not", bold=True, size=16, anchor="start")
pic.text(545, 204, "winter", size=16, anchor="start")
pic.text(661, 204, ")", bold=True, size=16)
pic.text(701, 236, ")", bold=True, size=16)
pic.box(425, 263, 290, 46, "", "green")
pic.text(441, 292, "4  (since", bold=True, size=16, anchor="start")
pic.text(528, 292, "2026-05", size=16, anchor="start")
pic.text(701, 292, ")", bold=True, size=16)
pic.text(726, 340, ")", bold=True, size=16)
pic.text(380, 386, "Same number, same node: a pair of parentheses is a node, and what stands inside are its children.", size=14, italic=True)
pic.save("code-as-data.svg")
