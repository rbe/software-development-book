"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(800, 330, "One test walks one way, the checker walks them all",
              "A net of states, from the start on the left. A test follows one way along the top and ends well. The checker follows every arrow "
              "and finds the bad state below: text 2 is written before the receipt for text 1 arrives.")
pic.box(10, 60, 90, 54, ["start"], "gray")
pic.box(140, 60, 110, 54, ["text 1", "on its way"], "gray")
pic.box(290, 60, 120, 54, ["workshop", "has text 1"], "gray")
pic.box(450, 60, 120, 54, ["confirmed,", "outbox empty"], "gray")
pic.box(610, 60, 170, 54, ["text 2 written,", "sent, confirmed"], "green")
pic.box(140, 200, 110, 54, ["text 2", "is written"], "gray")
pic.box(290, 200, 120, 54, ["workshop", "has text 1"], "gray")
pic.box(450, 200, 330, 54, ["receipt 1 arrives: outbox empty,", "and text 2 was never sent"], "red")
for x1, x2 in ((100, 136), (250, 286), (410, 446), (570, 606)):
    pic.line((x1, 87), (x2, 87), color="green")
pic.line((195, 116), (195, 196), color="dark")
pic.line((350, 116), (350, 196), color="dark")
pic.line((250, 227), (286, 227), color="red")
pic.line((410, 227), (446, 227), color="red")
pic.text(400, 35, "one good test", bold=True)
pic.text(400, 295, "one of the other orders, and only one of many", bold=True)
pic.save("orders.svg")
