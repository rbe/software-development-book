"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import COLORS, Drawing

pic = Drawing(760, 400, "The data model of Aimee",
              "Two tables. documents has the columns id, name, title, text, date and origin, and id is the primary key. words has the "
              "columns word, document_id and count, and word with document_id is the primary key. The arrow leads from document_id in "
              "words to id in documents: many words belong to one document. A note is a document with a date.")


def table(x, y, width, name, columns, color):
    fill, stroke = COLORS[color]
    height = 40 + 30 * len(columns)
    pic.raw(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="7" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>')
    pic.box(x, y, width, 36, name, color)
    for i, (column, note) in enumerate(columns):
        line = y + 60 + 30 * i
        pic.text(x + 14, line, column, bold="key" in note, anchor="start")
        pic.text(x + width - 14, line, note, size=13, anchor="end", italic=True)


table(20, 90, 270, "words", (("word", "primary key"), ("document_id", "primary and foreign key"), ("count", "how often")), "yellow")
table(470, 30, 270, "documents", (("id", "primary key"), ("name", "unique"), ("title", "the first line"), ("text", "everything below it"),
                                  ("date", "NULL if unknown"), ("origin", "folder or network")), "blue")
pic.line((290, 175), (380, 175), (380, 85), (470, 85))
pic.text(302, 167, "many", size=14, anchor="start")
pic.text(462, 77, "one", size=14, anchor="end")
pic.box(20, 290, 720, 90, ["A note is a document with a date.", "Search: word → words → document_id → documents. SQLite follows the arrow.",
                           "Delete a document, and its words go too."], "gray")
pic.save("data-model.svg")
