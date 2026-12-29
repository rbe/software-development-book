"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 520, "The parts of Aimee and their borders",
              "At the top aimeed and aimee-import, which put the parts together. Below aimeed: web, api, reader and watch. "
              "Below aimee-import: importer. web and api use search and store, search uses store. store, reader and importer "
              "use document, and document uses query. A red dashed arrow from store up to api is crossed out: it existed before.")
pic.box(24, 10, 546, 52, ["aimeed", "settings, puts the parts together"], "gray")
pic.box(600, 10, 136, 52, ["aimee-import"], "gray")
pic.box(24, 104, 140, 62, ["web", "pages, login"], "green")
pic.box(214, 104, 140, 62, ["api", "JSON"], "green")
pic.box(392, 104, 84, 62, ["reader", "files"], "blue")
pic.box(486, 104, 84, 62, ["watch", "changes"], "blue")
pic.box(600, 104, 136, 62, ["importer", "foreign formats"], "blue")
pic.box(84, 216, 190, 62, ["search", "order, excerpts"], "yellow")
pic.box(84, 326, 190, 62, ["store", "tables, SQL"], "blue")
pic.box(24, 430, 712, 34, ["document: states, titles, file names"], "white")
pic.box(24, 480, 712, 34, ["query: query language, words"], "white")
for x in (94, 284, 434, 528, 668):
    pic.line((x, 62), (x, 102))
pic.line((130, 166), (130, 214))
pic.line((240, 166), (240, 214))
pic.line((46, 166), (46, 357), (82, 357))
pic.line((300, 166), (300, 345), (276, 345))
pic.line((179, 278), (179, 324))
pic.line((179, 388), (179, 428))
pic.line((434, 166), (434, 428))
pic.line((668, 166), (668, 428))
pic.line((380, 464), (380, 479))
pic.line((274, 372), (336, 372), (336, 168), color="red", dashed=True)
pic.cross(336, 270)
pic.text(352, 300, "gone", color="red", anchor="start")
pic.save("borders.svg")

pic = Drawing(760, 250, "The states of a document",
              "new leads to read by the step Read, read to indexed by Index, indexed to searchable by Stored. "
              "From new, read and indexed, the step Fail leads to failed. No arrow leaves searchable or failed.")
for x, name, what, color in ((16, "new", "only a name", "blue"), (212, "read", "title and text", "blue"),
                             (408, "indexed", "words counted", "blue"), (604, "searchable", "in the database", "green")):
    pic.box(x, 44, 140, 66, [name, what], color)
for x, step in ((156, "Read"), (352, "Index"), (548, "Stored")):
    pic.line((x, 77), (x + 54, 77))
    pic.text(x + 27, 66, step, size=13, italic=True)
pic.box(212, 176, 140, 62, ["failed", "with a reason"], "red")
pic.line((86, 110), (86, 200), (210, 200), color="red")
pic.line((282, 110), (282, 174), color="red")
pic.line((478, 110), (478, 200), (354, 200), color="red")
pic.text(300, 148, "Fail", size=13, italic=True, color="red", anchor="start")
pic.text(604, 140, "a changed file begins", size=13, italic=True, anchor="start")
pic.text(604, 158, "again as a new document", size=13, italic=True, anchor="start")
pic.save("states.svg")
