"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 420, "Two doors, one number",
              "Time runs from left to right. Upper half: the north door reads 41, the south door reads 41, north writes 42, "
              "south writes 42. Two children were added, and the number grew by one. Lower half, with a lock: north reads 41 and "
              "writes 42 while south waits. Then south reads 42 and writes 43.")
for y, title, steps, end, color in (
        (10, "Without a lock", ((110, "north", "read", "41", "blue"), (240, "south", "read", "41", "yellow"),
                                (370, "north", "write", "42", "blue"), (500, "south", "write", "42", "yellow")), "42", "red"),
        (215, "With a lock", ((110, "north", "read", "41", "blue"), (240, "north", "write", "42", "blue"),
                              (370, "south", "read", "42", "yellow"), (500, "south", "write", "43", "yellow")), "43", "green")):
    pic.raw(f'<rect x="10" y="{y}" width="740" height="195" rx="7" fill="#f1f5f9"/>')
    pic.text(24, y + 24, title, bold=True, anchor="start")
    pic.text(24, y + 75, "north", anchor="start")
    pic.text(24, y + 139, "south", anchor="start")
    for x, door, action, number, shade in steps:
        pic.box(x, y + (45 if door == "north" else 109), 110, 50, [action, number], shade)
    pic.box(646, y + 77, 90, 50, ["number", end], color)
    pic.line((110, y + 176), (610, y + 176))
    pic.text(680, y + 181, "time", size=14, italic=True)
pic.raw('<rect x="110" y="324" width="240" height="50" rx="7" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="7 5"/>')
pic.text(230, 354, "waits for the lock", size=14, italic=True)
pic.save("race.svg")
