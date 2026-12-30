"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(800, 300, "Where the computer stands, from the 1950s to today",
              "Two levels. Below, shared and far away: batch processing in the 1950s, time sharing 1961, cloud 2006, rented AI 2022. "
              "Above, your own and close by: the personal computer 1979 and the AI on your own laptop. Arrows lead from left to right.")
pic.text(20, 30, "your own, close by", bold=True, anchor="start")
pic.text(20, 285, "shared, far away", bold=True, anchor="start")
for x, lines in ((20, ["1950s", "batch"]), (180, ["1961", "time sharing"]), (430, ["2006", "cloud"]), (590, ["2022", "rented AI"])):
    pic.box(x, 195, 115, 62, lines, "gray")
pic.box(290, 50, 160, 62, ["1979", "personal computer"], "blue")
pic.box(640, 50, 150, 62, ["today", "AI on your laptop"], "blue")
pic.line((139, 226), (176, 226))
pic.line((250, 192), (340, 116))
pic.line((400, 116), (475, 192))
pic.line((549, 226), (586, 226))
pic.line((655, 192), (700, 116))
pic.save("pendulum.svg")
