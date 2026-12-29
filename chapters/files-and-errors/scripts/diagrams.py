"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 430, "Overwriting and replacing",
              "Two ways to change dentist.txt, from left to right in time. Overwriting: the file holds the old text, "
              "then nothing, then half of the new text, then all of it. Replacing: a second file, dentist.txt.tmp, is empty, "
              "half full, then complete, while dentist.txt keeps the old text. One switch later, dentist.txt is new and the second file is gone.")
WIDTH, STEP, START = 128, 154, 146


def row(y, name, states):
    pic.text(130, y + 27, name, size=14, bold=True, anchor="end")
    for place, (label, color) in enumerate(states):
        if label:
            pic.box(START + place * STEP, y, WIDTH, 44, label, color, size=15)


def steps(y, names):
    for place, name in enumerate(names):
        x = START + place * STEP + WIDTH + 13
        pic.text(x, y, name, size=13, italic=True)


pic.text(14, 28, "Overwrite the only copy", bold=True, anchor="start", size=16)
steps(58, ['open with "w"', "write", "finish writing"])
row(70, "dentist.txt", [("old", "green"), ("empty", "red"), ("half", "red"), ("new", "green")])

pic.line((14, 150), (746, 150), arrow=False, width=1)

pic.text(14, 184, "Write beside it, then switch", bold=True, anchor="start", size=16)
steps(214, ["open .tmp, write", "finish, force to disk", "os.replace"])
row(226, "dentist.txt.tmp", [("", ""), ("half", "yellow"), ("complete", "yellow"), ("", "")])
row(286, "dentist.txt", [("old", "green"), ("old", "green"), ("old", "green"), ("new", "green")])
switch = START + 2 * STEP + WIDTH + 13
pic.line((switch, 222), (switch, 346), arrow=False, dashed=True, color="green")
pic.text(switch, 366, "the switch", size=13, bold=True, color="green")

pic.line((START, 396), (746, 396))
pic.text(START, 418, "time", size=13, italic=True, anchor="start")
pic.save("safe-replace.svg")
