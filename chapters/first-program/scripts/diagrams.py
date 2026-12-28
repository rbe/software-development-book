"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 372, "From text to output",
              "Python: at every start, the interpreter checks the form of aimee.py, translates it into bytecode and carries it out. "
              "Rust: the compiler checks aimee.rs once and writes the program aimee as a file with machine code. "
              "At every start, the processor carries out that file, without compiler and source code.")

pic.raw('<rect x="10" y="10" width="740" height="150" rx="7" fill="#f1f5f9"/>')
pic.text(24, 34, "Python, with an interpreter", bold=True, anchor="start")
pic.box(24, 60, 140, 72, ["aimee.py", "source code"], "blue")
pic.box(200, 60, 336, 72, ["python3", "checks the form, translates, carries out"], "yellow")
pic.box(588, 60, 148, 72, ["Output", "screen, notes.txt"], "green")
pic.line((164, 96), (198, 96))
pic.line((536, 96), (586, 96))
pic.text(368, 152, "all of this at every start", size=14, italic=True)

pic.raw('<rect x="10" y="176" width="740" height="186" rx="7" fill="#f1f5f9"/>')
pic.text(24, 200, "Rust, with a compiler", bold=True, anchor="start")
pic.box(24, 226, 116, 88, ["aimee.rs", "source code"], "blue")
pic.box(166, 226, 156, 88, ["rustc", "checks form,", "names and more"], "yellow")
pic.box(348, 226, 122, 88, ["aimee", "machine code"], "blue")
pic.box(500, 226, 100, 88, ["Processor", "carries out"], "yellow")
pic.box(626, 226, 114, 88, ["Output", "screen,", "notes.txt"], "green")
pic.line((140, 270), (164, 270))
pic.line((322, 270), (346, 270))
pic.line((470, 270), (498, 270))
pic.line((600, 270), (624, 270))
pic.line((485, 212), (485, 350), arrow=False, dashed=True)
pic.text(244, 342, "once, until the text changes", size=14, italic=True)
pic.text(614, 342, "at every start", size=14, italic=True)
pic.save("from-text-to-output.svg")
