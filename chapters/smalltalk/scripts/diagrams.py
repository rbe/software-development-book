"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 430, "Image and files",
              "Above, the way through files: a source file is translated, the program runs and ends, and everything it knew is gone. "
              "After a change, the way begins again on the left. "
              "Below, the image: classes, tools, your data and stopped programs live together on the virtual machine. "
              "Saving writes all of it into the file Pharo.image, and starting brings all of it back. "
              "Only the source code of your own package goes to Git, as text files.")

pic.raw('<rect x="10" y="10" width="740" height="150" rx="7" fill="#f1f5f9"/>')
pic.text(24, 34, "With files: Python, Go, Rust", bold=True, anchor="start")
pic.box(24, 54, 130, 62, ["Source files", "text"], "blue")
pic.box(200, 54, 160, 62, ["Compiler or", "interpreter"], "yellow")
pic.box(406, 54, 150, 62, ["Running program", "with its data"], "green")
pic.box(602, 54, 134, 62, ["The end", "all data gone"], "red")
pic.line((154, 85), (198, 85))
pic.line((360, 85), (404, 85))
pic.line((556, 85), (600, 85))
pic.line((669, 116), (669, 140), arrow=False)
pic.line((669, 140), (89, 140), arrow=False)
pic.line((89, 140), (89, 118))
pic.text(380, 134, "after every change, once more from the left", size=14, italic=True)

pic.raw('<rect x="10" y="176" width="740" height="244" rx="7" fill="#f1f5f9"/>')
pic.text(24, 200, "With an image: Smalltalk", bold=True, anchor="start")
pic.raw('<rect x="24" y="214" width="440" height="190" rx="7" fill="#e3f1e5" stroke="#2f6b3a" stroke-width="1.5"/>')
pic.text(244, 236, "Objects in memory, always running", bold=True)
pic.box(40, 250, 196, 44, ["Classes and methods"], "white")
pic.box(252, 250, 196, 44, ["Browser, debugger"], "white")
pic.box(40, 304, 196, 44, ["Your data"], "white")
pic.box(252, 304, 196, 44, ["Stopped programs"], "white")
pic.box(40, 360, 408, 34, ["Virtual machine"], "yellow")
pic.box(592, 214, 144, 70, ["Pharo.image", "all of it"], "blue")
pic.box(592, 334, 144, 70, ["Files in Git", "your code only"], "blue")
pic.line((464, 236), (590, 236))
pic.text(528, 229, "save", size=14, italic=True)
pic.line((590, 262), (466, 262))
pic.text(528, 279, "start", size=14, italic=True)
pic.line((464, 369), (590, 369), both=True)
pic.text(528, 361, "commit, load", size=14, italic=True)
pic.save("image-and-files.svg")
