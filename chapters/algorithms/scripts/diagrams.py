"""Draws the diagrams of this chapter. Run with: make diagrams"""
from math import log2

from svg import Drawing

LEFT, BOTTOM, WIDTH, HEIGHT = 70, 340, 520, 300
ITEMS, STEPS = 60, 600


def point(items, steps):
    return LEFT + items / ITEMS * WIDTH, BOTTOM - steps / STEPS * HEIGHT


pic = Drawing(760, 400, "How the number of steps grows",
              "Four curves for 1 to 60 items and up to 600 steps. The curve n squared leaves the picture at 24 items. "
              "n log n reaches 354 steps at 60 items, n reaches 60, and log n stays below 6. "
              "In a small marked corner at up to 5 items, all four lie close together.")
x, y = point(5, 30)
pic.raw(f'<rect x="{LEFT}" y="{y:.0f}" width="{x - LEFT:.0f}" height="{BOTTOM - y:.0f}" fill="#fdf0d5" stroke="#8a5a00" stroke-width="1.5"/>')
pic.line((LEFT, BOTTOM), (LEFT + WIDTH + 8, BOTTOM))
pic.line((LEFT, BOTTOM), (LEFT, 24))
for items in (20, 40, 60):
    pic.text(point(items, 0)[0], BOTTOM + 20, str(items), size=14)
for steps in (200, 400, 600):
    pic.text(LEFT - 8, point(0, steps)[1] + 5, str(steps), size=14, anchor="end")
pic.text(LEFT + WIDTH / 2, BOTTOM + 44, "items", size=14, italic=True)
pic.text(LEFT + 8, 26, "steps", size=14, italic=True, anchor="start")
CURVES = [("#9b2c1f", lambda n: n * n), ("#8a5a00", lambda n: n * log2(n)), ("#1d4e89", lambda n: n), ("#2f6b3a", log2)]
for color, steps_for in CURVES:
    places = [point(n / 4, steps_for(n / 4)) for n in range(4, ITEMS * 4 + 1) if steps_for(n / 4) <= STEPS]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in places)
    pic.raw(f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="3"/>')
pic.text(290, 50, "O(n²): compare all pairs", size=14, anchor="start")
pic.text(602, 160, "O(n log n):", size=14, anchor="start")
pic.text(602, 178, "sort", size=14, anchor="start")
pic.text(602, 304, "O(n): walk through", size=14, anchor="start")
pic.text(610, 330, "O(log n): halve", size=14, anchor="start")
pic.save("growth.svg")

pic = Drawing(760, 330, "Merge sort, from single values to one list",
              "Eight single values in the top row: 7, 3, 8, 1, 6, 2, 5, 4. In the second row they are merged into four sorted pairs, "
              "in the third into two sorted lists of four, in the last into one sorted list of eight. Every row holds eight values.")
ROWS = [[[7], [3], [8], [1], [6], [2], [5], [4]], [[3, 7], [1, 8], [2, 6], [4, 5]], [[1, 3, 7, 8], [2, 4, 5, 6]], [[1, 2, 3, 4, 5, 6, 7, 8]]]
NOTES = ["single values", "8 values merged", "8 values merged", "8 values merged"]
for number, lists in enumerate(ROWS):
    y = 20 + number * 80
    width = 560 / len(lists)
    for place, values in enumerate(lists):
        x = 10 + place * width
        pic.box(x + 6, y, width - 12, 42, ", ".join(map(str, values)), "green" if number == 3 else "gray" if number == 0 else "blue")
        if number > 0:
            pic.line((x + 0.25 * width, y - 36), (x + 0.38 * width, y - 3))
            pic.line((x + 0.75 * width, y - 36), (x + 0.62 * width, y - 3))
    pic.text(585, y + 26, NOTES[number], size=14, anchor="start", italic=True)
pic.save("merge-sort.svg")
