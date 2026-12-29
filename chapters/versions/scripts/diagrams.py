"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 420, "The history of Aimee before and after a merge",
              "Above, before the merge: the commit README points back to the commit End of part I. Two commits point back to README: "
              "README again, to which the name main points, and Usage text, to which the name usage points. "
              "Below, after the merge: a new commit Merge points back to README again and to Usage text. "
              "The name main now points to Merge, the name usage still to Usage text.")
W, H = 128, 44
for title, top, merged in (("before the merge", 0, False), ("after the merge", 215, True)):
    pic.text(20, top + 24, title, bold=True, anchor="start")
    main, side = top + 92, top + 160
    pic.box(20, main - H / 2, W, H, "End of part I", "gray", bold=0, size=14)
    pic.box(196, main - H / 2, W, H, "README", "gray", bold=0, size=14)
    pic.box(372, main - H / 2, W, H, "README again", "blue", bold=0, size=14)
    pic.box(372, side - H / 2, W, H, "Usage text", "yellow", bold=0, size=14)
    pic.line((196, main), (150, main))
    pic.line((372, main), (326, main))
    pic.line((372, side), (260, side), (260, main + H / 2 + 2))
    x = 372
    if merged:
        x = 548
        pic.box(x, main - H / 2, W, H, "Merge", "green", bold=0, size=14)
        pic.line((x, main), (502, main))
        pic.line((x + W / 2, main + H / 2), (x + W / 2, side - 12), (502, side - 12))
    pic.text(x + W / 2, main - 52, "main", bold=True, size=14)
    pic.line((x + W / 2, main - 46), (x + W / 2, main - H / 2 - 2), dashed=True)
    pic.text(556, side + 17, "usage", bold=True, size=14, anchor="start")
    pic.line((550, side + 12), (502, side + 12), dashed=True)
pic.save("commits.svg")
