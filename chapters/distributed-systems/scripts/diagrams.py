"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 400, "Two devices, one conflict",
              "Two lines run from left to right in time, above the workshop, below the train. At first both have change "
              "workshop-1. Then the connection is cut, shown as a gray area. In it, the workshop makes change workshop-4 "
              "and the train change train-4. Neither knows the other. After the connection is back, the train fetches "
              "workshop-4, finds the conflict, and delivers two notes. In the end, both devices have both texts.")
pic.raw('<rect x="222" y="62" width="250" height="276" rx="7" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5" stroke-dasharray="7 5"/>')
pic.text(347, 206, "no connection", italic=True)
pic.text(20, 34, "Workshop", bold=True, anchor="start")
pic.text(20, 380, "Train", bold=True, anchor="start")
pic.line((20, 110), (745, 110))
pic.line((20, 290), (745, 290))
pic.box(30, 84, 150, 52, ["442 Hz", "workshop 1"], "white")
pic.box(30, 264, 150, 52, ["442 Hz", "workshop 1"], "white")
pic.line((105, 136), (105, 262), color="green")
pic.box(250, 84, 190, 52, ["442 Hz, 3 March", "workshop 4"], "blue")
pic.box(250, 264, 190, 52, ["440 Hz", "train 4"], "yellow")
pic.line((490, 110), (520, 288), color="green")
pic.text(516, 176, "fetch", size=14, anchor="start")
pic.line((560, 290), (590, 112), color="green")
pic.text(586, 230, "deliver", size=14, anchor="start")
pic.box(600, 74, 135, 72, ["both texts", "workshop 4", "train 4"], "green")
pic.box(600, 254, 135, 72, ["both texts", "workshop 4", "train 4"], "green")
pic.save("sync.svg")
