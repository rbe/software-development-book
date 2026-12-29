"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 420, "Who depends on whom, before and now",
              "Two pictures side by side. Before: search leads down to store, which holds the words and the SQL, "
              "and store leads down to the SQLite driver. Now: search leads to store, which holds only the interfaces "
              "Reader and Writer and their words. From below, store/sqlite and store/memory lead up to store. "
              "Only store/sqlite leads on to the SQLite driver.")
pic.text(150, 26, "Before", size=16, bold=True)
pic.box(50, 48, 200, 56, ["search", "order, excerpts"], "yellow")
pic.box(50, 176, 200, 62, ["store", "words, tables, SQL"], "blue")
pic.box(50, 330, 200, 50, ["SQLite driver"], "gray")
pic.line((150, 104), (150, 174))
pic.line((150, 238), (150, 328))
pic.raw('<line x1="300" y1="16" x2="300" y2="404" stroke="#64748b" stroke-dasharray="6 5"/>')
pic.text(530, 26, "Now", size=16, bold=True)
pic.box(430, 48, 200, 56, ["search", "order, excerpts"], "yellow")
pic.box(400, 150, 260, 62, ["store", "Reader, Writer, and their words"], "white")
pic.box(340, 256, 180, 50, ["store/sqlite", "tables, SQL"], "blue")
pic.box(546, 256, 180, 50, ["store/memory", "a map"], "blue")
pic.box(340, 354, 180, 50, ["SQLite driver"], "gray")
pic.line((530, 104), (530, 148))
pic.line((450, 256), (450, 214), color="green")
pic.line((620, 256), (620, 214), color="green")
pic.line((430, 306), (430, 352))
pic.save("solid-storage.svg")
