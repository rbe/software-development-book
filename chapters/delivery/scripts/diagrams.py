"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 452, "The pipeline of Aimee",
              "Five stations from left to right: commit, tests, image, server, visitor. Every branch goes through the tests and the "
              "image, only main goes on to the server. Below each station stands what stops a change there: a red test or a wrong format; "
              "an image that does not build or does not start; a version that does not get well on the server, which returns to the "
              "version before by itself; another version than expected, seen from outside. Below that, an arrow leads from the visitor "
              "back to the server: back, by hand, for a fault that no station has noticed.")

pic.box(150, 34, 292, 146, [], "white", dashed=True)
pic.text(296, 56, "every branch", size=14, italic=True)
pic.box(454, 34, 294, 146, [], "white", dashed=True)
pic.text(601, 56, "only main, with the key", size=14, italic=True)
stations = [(12, "Commit", "git push", "blue"), (164, "Tests", "make check", "green"), (314, "Image", "image.sh", "green"),
            (468, "Server", "receive.sh", "yellow"), (618, "Visitor", "/health", "yellow")]
for x, name, what, color in stations:
    pic.box(x, 82, 116, 66, [name, what], color)
for x in (128, 280, 430, 584):
    pic.line((x, 115), (x + 33, 115))

stops = [(164, ["a red test,", "a wrong format"]), (314, ["does not build,", "does not start"]),
         (468, ["does not get well:", "returns by itself"]), (618, ["another version", "answers"])]
for x, lines in stops:
    pic.line((x + 58, 148), (x + 58, 226), color="red")
    pic.box(x - 9, 228, 134, 58, lines, "red", bold=0, size=14)
pic.text(76, 252, "Stops", size=15, bold=True)
pic.text(76, 272, "a change:", size=15, bold=True)

pic.line((676, 286), (676, 356), arrow=False)
pic.line((676, 356), (526, 356), arrow=False)
pic.line((526, 356), (526, 290))
pic.text(601, 380, "back: by hand, for a fault", size=14)
pic.text(601, 400, "that no station has noticed", size=14)
pic.text(180, 366, "The further to the right a fault is found,", size=14, italic=True)
pic.text(180, 386, "the more people have seen it.", size=14, italic=True)
pic.save("pipeline.svg")
