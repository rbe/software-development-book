"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 250, "The two gulfs between a person and a program",
              "On the left the person with a goal, on the right the program. The upper arrow leads from the person to the program: "
              "how do I do it? A signifier bridges it. The lower arrow leads back: what has happened? Feedback bridges it.")
pic.box(20, 65, 170, 120, ["Person", "has a goal and", "a model in mind"], "blue")
pic.box(570, 65, 170, 120, ["Program", "has a state and", "its own model"], "gray")
pic.line((195, 90), (565, 90))
pic.line((565, 160), (195, 160))
pic.text(380, 48, "before the action: how do I do it?", bold=True)
pic.text(380, 74, "bridge: signifiers, clear words", size=14, italic=True)
pic.text(380, 190, "after the action: what has happened?", bold=True)
pic.text(380, 214, "bridge: feedback, at once", size=14, italic=True)
pic.save("gulfs.svg")
