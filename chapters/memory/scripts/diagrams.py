"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

# 1. The neighbor behind the buffer
pic = Drawing(760, 262, "What the neighbor gets",
              "The word telescope and its zero fit into the sixteen places, and count is 3. "
              "Of electrocardiogram, the seventeenth letter m and the zero land in the bytes of count, which becomes 109.")
STEP, LEFT = 34, 34


def row(top, heading, letters, count, answer, bad):
    pic.text(LEFT, top - 26, heading, bold=True, anchor="start")
    pic.text(LEFT + 20 * STEP, top - 26, answer, bold=True, anchor="end", color="red" if bad else "green")
    for place in range(20):
        content = letters[place] if place < len(letters) else ""
        if place < 16:
            color = "blue" if content else "gray"
        else:
            content = content or count[place - 16]
            color = "red" if bad and place < 18 else "yellow"
        pic.box(LEFT + place * STEP, top, STEP, 36, [content], color, rx=0)
        pic.text(LEFT + place * STEP + STEP / 2, top - 7, str(place), size=11)
    pic.text(LEFT + 8 * STEP, top + 56, "word, 16 bytes", size=14, italic=True)
    pic.text(LEFT + 18 * STEP, top + 56, "count, 4 bytes", size=14, italic=True)


row(56, "telescope fits", list("telescope") + ["0"], ["3", "0", "0", "0"], "count = 3", False)
row(182, "electrocardiogram does not", list("electrocardiogram") + ["0"], ["", "", "0", "0"], "count = 109", True)
pic.save("overflow.svg")

# 2. The old address after free
pic = Drawing(760, 300, "Stack and heap before and after free",
              "First, title on the stack leads to Terrace boards on the heap. After free, title still leads to the place, which is free. "
              "After the next malloc, title and code both lead to the place, which now holds bike lock 7391.")
STATES = [("1. before free", "title", None, ["Terrace", "boards"], "blue"),
          ("2. after free(title)", "title", None, ["free"], "gray"),
          ("3. after the next malloc", "title", "code", ["bike lock", "7391"], "yellow")]
for number, (heading, first, second, content, color) in enumerate(STATES):
    x = 10 + number * 250
    pic.raw(f'<rect x="{x}" y="10" width="240" height="280" rx="7" fill="#f1f5f9"/>')
    pic.text(x + 120, 36, heading, bold=True)
    pic.text(x + 52, 66, "Stack", size=14, italic=True)
    pic.text(x + 178, 66, "Heap", size=14, italic=True)
    pic.box(x + 14, 90, 76, 46, [first], "white" if number == 0 else "red")
    if second:
        pic.box(x + 14, 200, 76, 46, [second], "white")
        pic.line((x + 90, 223), (x + 126, 186))
    pic.box(x + 128, 138, 102, 62, content, color, bold=2, dashed=number == 1)
    if number == 0:
        pic.line((x + 90, 113), (x + 126, 150))
    else:
        pic.line((x + 90, 113), (x + 126, 150), color="red", dashed=True)
pic.save("stack-and-heap.svg")
