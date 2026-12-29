"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 372, "How much of Aimee each kind of test touches",
              "Three columns for three test files, one row for each part of Aimee. test_text.py touches only text.py. "
              "test_questions.py touches text.py, notes.py, index.py, ranking.py and the files. "
              "test_aimee.py touches all of these and aimee.py. Below stands the time of the slowest test: "
              "under 5 milliseconds, under 5 milliseconds, 100 milliseconds.")
KINDS = [("unit test", "test_text.py", 1, 1, "blue"), ("integration test", "test_questions.py", 0, 5, "yellow"),
         ("the whole program", "test_aimee.py", 0, 6, "green")]
PARTS = ["files on the disk", "text.py", "notes.py", "index.py", "ranking.py", "aimee.py"]
TIMES = ["under 5 ms", "under 5 ms", "100 ms"]
RED = ["look in text.py", "look in four modules", "look everywhere"]
BOTTOM = 270
for number, part in enumerate(PARTS):
    pic.text(150, BOTTOM + 21 - number * 38, part, size=14, anchor="end")
for column, (kind, name, first, last, color) in enumerate(KINDS):
    x = 170 + column * 195
    pic.text(x + 85, 26, kind, bold=True)
    pic.text(x + 85, 46, name, size=13)
    for number in range(len(PARTS)):
        touched = number == 1 if column == 0 else first <= number < last
        pic.box(x, BOTTOM - number * 38, 170, 32, ("reads" if column == 1 else "reads, writes") if touched and number == 0 else "runs" if touched else "", color if touched else "gray", bold=0, size=13)
    pic.text(x + 85, 332, TIMES[column], size=14)
    pic.text(x + 85, 356, RED[column], size=14)
pic.text(150, 332, "slowest test", size=14, anchor="end", italic=True)
pic.text(150, 356, "if it turns red", size=14, anchor="end", italic=True)
pic.save("kinds-of-tests.svg")
