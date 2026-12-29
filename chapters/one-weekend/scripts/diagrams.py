"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

HOUR = 78  # width of one hour
LEFT = 124

pic = Drawing(760, 322, "The hours of the weekend",
              "Three rows with blocks as long as the planned hours, 16 in all. Friday evening: cut down, 2 hours. "
              "Saturday: rules and examples, 3 hours, then build, 4 hours. "
              "Sunday: check, 2 hours, deliver, 2 hours, show, 1 hour, reserve, 2 hours.")

rows = (
    ("Friday", "2 hours", [(2, "Cut down", "yellow")]),
    ("Saturday", "7 hours", [(3, "Rules, examples", "yellow"), (4, "Build", "blue")]),
    ("Sunday", "7 hours", [(2, "Check", "green"), (2, "Deliver", "green"), (1, "Show", "green"), (2, "Reserve", "gray")]),
)
for number, (day, sum_of_hours, blocks) in enumerate(rows):
    y = 14 + 84 * number
    pic.text(14, y + 28, day, bold=True, anchor="start", size=16)
    pic.text(14, y + 50, sum_of_hours, anchor="start", size=14)
    x = LEFT
    for hours, name, color in blocks:
        pic.box(x, y, hours * HOUR - 6, 64, [name, f"{hours} h"], color, dashed=color == "gray")
        x += hours * HOUR

pic.line((LEFT, 278), (LEFT + 7 * HOUR, 278), arrow=False)
for hour in range(8):
    pic.line((LEFT + hour * HOUR, 272), (LEFT + hour * HOUR, 284), arrow=False)
    pic.text(LEFT + hour * HOUR, 304, str(hour), size=14)
pic.text(14, 304, "hours", anchor="start", size=14)
pic.save("schedule.svg")
