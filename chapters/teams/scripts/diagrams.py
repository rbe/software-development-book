"""Draws the diagrams of this chapter. Run with: make diagrams"""
from math import cos, pi, sin

from svg import Drawing

pic = Drawing(760, 300, "Two green branches, one red merge",
              "Two branches leave main. On the branch meters, the function distance changes its unit, and the tests are green. "
              "On the branch minutes, a new file relies on kilometers, and the tests are green. After the merge there is no "
              "conflict in Git, and the tests are red.")
pic.box(10, 118, 120, 64, ["main", "in kilometers"], "gray")
pic.box(200, 30, 250, 74, ["branch meters", "distance now gives meters", "4 tests green"], "green")
pic.box(200, 196, 250, 74, ["branch minutes", "a new file expects kilometers", "5 tests green"], "green")
pic.box(540, 104, 210, 92, ["merge", "no conflict in Git", "meters used as kilometers", "1 test red"], "red")
pic.line((130, 138), (165, 138), (165, 67), (198, 67))
pic.line((130, 162), (165, 162), (165, 233), (198, 233))
pic.line((450, 67), (495, 67), (495, 130), (538, 130))
pic.line((450, 233), (495, 233), (495, 170), (538, 170))
pic.save("semantic-conflict.svg")

pic = Drawing(760, 300, "Ways between people",
              "Three groups of dots on circles, each dot joined with every other. 3 people have 3 lines, 5 people have 10 lines, "
              "10 people have 45 lines.")
for x, people in ((130, 3), (380, 5), (630, 10)):
    dots = [(round(x + 95 * sin(2 * pi * i / people)), round(122 - 95 * cos(2 * pi * i / people))) for i in range(people)]
    for i, a in enumerate(dots):
        for b in dots[i + 1:]:
            pic.line(a, b, arrow=False, color="dark", width=1.2)
    for a, b in dots:
        pic.raw(f'<circle cx="{a}" cy="{b}" r="10" fill="#0f172a"/>')
    pic.text(x, 262, f"{people} people", bold=True)
    pic.text(x, 284, f"{people * (people - 1) // 2} lines")
pic.save("ways.svg")
