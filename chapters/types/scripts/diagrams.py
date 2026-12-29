"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 430, "Two questions about a type system",
              "Two axes. From left to right: checked before the start, that is static, or during the run, that is dynamic. "
              "From top to bottom: strong, a wrong mixture is refused, or weak, it is converted. Go and Rust are static and strong, "
              "Python is dynamic and strong, C is static and weak, JavaScript is dynamic and weak.")
pic.text(270, 28, "static: checked before the start", bold=True)
pic.text(590, 28, "dynamic: checked during the run", bold=True)
pic.text(14, 140, "strong:", bold=True, anchor="start", size=14)
pic.text(14, 160, "refuses", anchor="start", size=14)
pic.text(14, 320, "weak:", bold=True, anchor="start", size=14)
pic.text(14, 340, "converts", anchor="start", size=14)
for x, y, color in ((116, 46, "#e3f1e5"), (436, 46, "#e0ecf8"), (116, 236, "#fdf0d5"), (436, 236, "#f9e1de")):
    pic.raw(f'<rect x="{x}" y="{y}" width="310" height="180" rx="7" fill="{color}"/>')
pic.box(136, 72, 128, 50, "Rust", "green")
pic.box(280, 72, 128, 50, "Go", "green")
pic.text(271, 162, '"35" + 1 is not compiled', size=14)
pic.text(271, 190, "you hear of it: at your desk", size=14, italic=True)
pic.box(527, 72, 128, 50, "Python", "blue")
pic.text(591, 162, '"35" + 1 stops the program', size=14)
pic.text(591, 190, "you hear of it: when the line runs", size=14, italic=True)
pic.box(207, 262, 128, 50, "C", "yellow")
pic.text(271, 352, '"35" + 1 gives 5', size=14)
pic.text(271, 380, "you may never hear of it", size=14, italic=True)
pic.box(527, 262, 128, 50, "JavaScript", "red")
pic.text(591, 352, '"35" + 1 gives 351', size=14)
pic.text(591, 380, "you may never hear of it", size=14, italic=True)
pic.save("type-systems.svg")
