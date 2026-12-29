"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 286, "Where the time of one search goes",
              "Bars from the profile of one search in 2,000 notes: splitting texts 1.39 seconds, filling the index 0.24, "
              "waiting for the Go program 0.13, reading the files 0.08, everything else 0.03. Reading the files was the guess.")
rows = [("splitting texts", 1.39, "blue"), ("filling the index", 0.24, "blue"), ("waiting for the Go program", 0.13, "blue"),
        ("reading the files", 0.08, "red"), ("everything else", 0.03, "blue")]
for i, (name, seconds, color) in enumerate(rows):
    y = 20 + i * 50
    pic.text(222, y + 22, name, anchor="end")
    pic.box(236, y, round(seconds * 320), 34, "", color, rx=3)
    pic.text(236 + round(seconds * 320) + 10, y + 22, f"{seconds:.2f} s", anchor="start", bold=True)
pic.text(330, 192, "Milan's suspect", anchor="start", italic=True, color="red")
pic.line((236, 12), (236, 262), arrow=False)
pic.save("profile.svg")

pic = Drawing(760, 330, "One line of the cache",
              "Two copies of the same table. Row by row, one load from memory brings sixteen neighbors, and all sixteen are used. "
              "Column by column, every step loads another line and uses one number of it.")


def table(left, title, note, used, loaded):
    pic.text(left + 160, 30, title, bold=True)
    for row in range(6):
        for column in range(16):
            x, y = left + column * 20, 50 + row * 34
            fill, stroke = ("#e3f1e5", "#2f6b3a") if used(row, column) else ("#fdf0d5", "#8a5a00") if loaded(row) else ("#f1f5f9", "#64748b")
            pic.raw(f'<rect x="{x}" y="{y}" width="20" height="26" fill="{fill}" stroke="{stroke}"/>')
    pic.text(left + 160, 282, note[0])
    pic.text(left + 160, 304, note[1])


table(24, "row by row", ["one line loaded,", "16 numbers used"], lambda r, c: r == 0, lambda r: r == 0)
table(416, "column by column", ["six lines loaded,", "6 numbers used"], lambda r, c: c == 0, lambda r: True)
pic.line((30, 63), (338, 63), color="green")
pic.line((426, 54), (426, 246), color="green")
pic.save("cache-line.svg")
