"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 286, "A deep and a shallow function",
              "Two functions, each drawn as a yellow bar for what the caller must know and a blue body for the work it hides. "
              "distance has a narrow bar, two words in and a number out, and a tall body. "
              "score_word has a wide bar with four parameters, and a body of one line.")
pic.text(150, 26, "distance: deep", bold=True)
pic.box(40, 42, 220, 54, ["two words in,", "a number out"], "yellow", bold=0, size=14)
pic.box(40, 96, 220, 170, ["a table of rows", "three kinds of change", "the cheapest way", "through all of them"], "blue", bold=0, size=14)
pic.text(540, 26, "score_word: shallow", bold=True)
pic.box(340, 42, 400, 54, ["a word, the list of found words, all notes,", "the index, and a hit must exist"], "yellow", bold=0, size=14)
pic.box(340, 96, 400, 36, ["one multiplication"], "blue", bold=0, size=14)
pic.box(340, 206, 24, 20, "", "yellow")
pic.text(374, 221, "what you must know to use it", size=14, anchor="start")
pic.box(340, 240, 24, 20, "", "blue")
pic.text(374, 255, "what it does for you", size=14, anchor="start")
pic.save("deep-and-shallow.svg")
