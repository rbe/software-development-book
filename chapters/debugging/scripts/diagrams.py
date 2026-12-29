"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 372, "Narrowing down a fault",
              "A cycle of four stations: collect facts, make one guess that could be wrong, predict what an experiment will show, "
              "run it and write it down. If the guess is refuted, a new fact is there and the cycle starts again. "
              "If it is confirmed, one more question follows: can I switch the fault on and off? Only then the repair begins. "
              "A dashed red line leads from the guess straight to the repair: the shortcut that beginners take.")

pic.box(24, 36, 190, 76, ["Facts", "what I have seen"], "blue")
pic.box(284, 36, 190, 76, ["One guess", "that could be wrong"], "yellow")
pic.box(284, 176, 190, 76, ["Experiment", "prediction first"], "yellow")
pic.box(24, 176, 190, 76, ["Notebook", "result, one line"], "blue")
pic.box(546, 176, 190, 76, ["On and off?", "I can switch the fault"], "green")
pic.box(546, 36, 190, 76, ["Repair", "with a test"], "green")
pic.line((214, 74), (282, 74))
pic.line((379, 112), (379, 174))
pic.line((284, 214), (216, 214))
pic.line((119, 176), (119, 114))
pic.text(130, 150, "refuted: a new fact", size=14, italic=True, anchor="start")
pic.line((119, 252), (119, 312), (641, 312), (641, 254))
pic.text(380, 334, "confirmed", size=14, italic=True)
pic.line((641, 176), (641, 114))
pic.line((474, 74), (544, 74), color="red", dashed=True)
pic.text(510, 24, "the shortcut", size=14, italic=True, color="red")
pic.save("narrowing.svg")
