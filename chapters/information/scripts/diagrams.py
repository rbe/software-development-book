"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 380, "Huffman tree for the text banana bread",
              "From the root with 12 characters, 0 leads to a group of 4 with e, r and n, and 1 to a group of 8 with space, d, b and a. "
              "Each way from the root to a character is its code: n is 01, a is 11, e is 000, r is 001, b is 101, space is 1000, d is 1001.")
NODES = {"": (400, 40, "12"), "0": (200, 120, "4"), "1": (570, 120, "8"), "00": (120, 200, "2"), "10": (480, 200, "4"), "100": (400, 280, "2")}
LEAVES = {"01": (280, 200, "n", 2), "11": (660, 200, "a", 4), "000": (70, 280, "e", 1), "001": (175, 280, "r", 1),
          "101": (560, 280, "b", 2), "1000": (345, 350, "space", 1), "1001": (460, 350, "d", 1)}
PLACES = {code: place[:2] for code, place in {**NODES, **LEAVES}.items()}
for code, (x, y) in PLACES.items():
    if code:
        px, py = PLACES[code[:-1]]
        pic.line((px, py + 16), (x, y - 17), arrow=False)
        pic.text((px + x) / 2 + (-12 if code[-1] == "0" else 12), (py + y) / 2 + 2, code[-1], bold=True, color="red")
for x, y, count in NODES.values():
    pic.box(x - 24, y - 16, 48, 32, count, "gray")
for x, y, name, count in LEAVES.values():
    pic.box(x - 42, y - 16, 84, 32, f"{name}: {count}", "green")
pic.save("huffman-tree.svg")

pic = Drawing(760, 290, "The three checks of Hamming's code",
              "Seven places. Check 1 covers 1, 3, 5, 7. Check 2 covers 2, 3, 6, 7. Check 4 covers 4, 5, 6, 7. "
              "Place 5 is wrong, so check 1 and check 4 fail, and 1 plus 4 is 5.")
WRONG = 5
for place in range(1, 8):
    x = 130 + (place - 1) * 68
    pic.box(x, 20, 58, 50, [str(place), "check" if place in (1, 2, 4) else "data"], "red" if place == WRONG else "gray" if place in (1, 2, 4) else "blue", size=13)
for row, check in enumerate((1, 2, 4)):
    y = 95 + row * 52
    fails = WRONG & check
    pic.text(118, y + 25, f"check {check}", anchor="end")
    for place in range(1, 8):
        if place & check:
            pic.box(130 + (place - 1) * 68, y, 58, 38, "watched", "red" if place == WRONG else "yellow", bold=0, size=12)
    pic.text(620, y + 25, "fails" if fails else "fits", anchor="start", bold=bool(fails), color="red" if fails else "green")
pic.text(620, 268, "1 + 4 = 5", anchor="start", bold=True, color="red")
pic.save("hamming.svg")
