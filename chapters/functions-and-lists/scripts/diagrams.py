"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import COLORS, Drawing

pic = Drawing(760, 356, "What happens at a function call",
              "Left the main program, right the function shorten. The call shorten(note, 16) jumps to the function "
              "and hands over the text and the number 16. Inside, they are called text and length. "
              "return brings the shortened text back to the place of the call, where it is stored as short. "
              "Then the main program goes on with print.")

pic.raw('<rect x="10" y="10" width="330" height="336" rx="7" fill="#f1f5f9"/>')
pic.text(26, 36, "Main program", bold=True, anchor="start")
pic.box(26, 54, 298, 52, ['note = "The soup needs ..."'], "blue", bold=0)
pic.box(26, 132, 298, 88, ["short = shorten(note, 16)", "waits until the function is done"], "yellow")
pic.box(26, 246, 298, 52, ["print(short)"], "blue", bold=0)
pic.line((175, 106), (175, 130))
pic.line((175, 220), (175, 244))

pic.raw('<rect x="450" y="10" width="300" height="336" rx="7" fill="#f1f5f9"/>')
pic.text(466, 36, "Function shorten", bold=True, anchor="start")
pic.box(466, 54, 268, 74, ["Parameters", "text and length get their values"], "blue")
pic.box(466, 158, 268, 52, ["if len(text) <= length:"], "yellow", bold=0)
pic.box(466, 240, 268, 74, ["return ...", "the function ends here"], "green")
pic.line((600, 128), (600, 156))
pic.line((600, 210), (600, 238))

pic.line((324, 150), (386, 150), (386, 91), (464, 91))
pic.text(395, 48, "1. jumps,", size=14, italic=True)
pic.text(395, 66, "hands over", size=14, italic=True)
pic.line((466, 277), (386, 277), (386, 202), (326, 202), color="green")
pic.text(395, 302, "2. returns,", size=14, italic=True)
pic.text(395, 320, "brings a value", size=14, italic=True)
pic.save("function-call.svg")

pic = Drawing(760, 270, "Boxes in boxes",
              "The attic holds skis, a box and a tent. The box holds cups, plates and another box. That one holds spoons. "
              "Each box reports its number to the box around it: the innermost 1, the middle one 3, the attic 5.")


def nest(x, y, w, h, color):
    fill, stroke = COLORS[color]
    pic.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')


nest(10, 10, 740, 250, "gray")
pic.text(28, 38, "attic: 1 + 3 + 1 = 5", bold=True, anchor="start")
pic.box(28, 120, 90, 48, ["skis"], bold=0)
pic.box(640, 120, 92, 48, ["tent"], bold=0)
nest(140, 54, 480, 188, "yellow")
pic.text(158, 82, "box: 1 + 1 + 1 = 3", bold=True, anchor="start")
pic.box(158, 130, 90, 48, ["cups"], bold=0)
pic.box(264, 130, 90, 48, ["plates"], bold=0)
nest(376, 96, 226, 128, "green")
pic.text(394, 124, "smallest box: 1", bold=True, anchor="start")
pic.box(440, 146, 98, 48, ["spoons"], bold=0)
pic.save("boxes.svg")
