"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

TAGS = [203, 207, 208, 211, 212, 214, 219, 220, 226, 231]
pic = Drawing(800, 330, "The three zones of a binary search for 214",
              "The same ten numbers four times. On the left grows the zone of numbers smaller than 214, on the right the zone of numbers "
              "that are not smaller. The zone in between, where nobody has looked, shrinks from ten numbers to five, two and none.")
for row, (name, low, high) in enumerate((("start", 0, 10), ("round 1", 0, 5), ("round 2", 3, 5), ("end", 5, 5))):
    y = 30 + row * 65
    pic.text(20, y + 25, name, bold=True, anchor="start")
    for place, tag in enumerate(TAGS):
        pic.box(110 + place * 66, y, 60, 40, [str(tag)], "blue" if place < low else "green" if place >= high else "gray")
for x, color, words in ((110, "blue", "smaller than 214"), (340, "gray", "nobody has looked"), (570, "green", "not smaller")):
    pic.box(x, 295, 22, 22, [""], color)
    pic.text(x + 32, 312, words, anchor="start")
pic.save("zones.svg")
