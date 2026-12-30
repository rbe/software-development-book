"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(800, 300, "Who has to be trusted when a machine checks the proof",
              "A person writes the promise. An AI writes program and proof. Both go to the checker, which says yes or no. The AI need not be "
              "trusted. The promise and the checker must be.")
pic.box(20, 40, 210, 70, ["the promise", "requires, ensures"], "blue")
pic.text(125, 28, "a person reads every word", italic=True)
pic.box(20, 190, 210, 70, ["program and proof", "written by an AI"], "gray")
pic.text(125, 285, "nobody has to believe it", italic=True)
pic.box(330, 115, 180, 70, ["the checker", "Dafny, Lean"], "blue")
pic.text(420, 210, "small or much tested", italic=True)
pic.box(620, 40, 150, 70, ["accepted"], "green")
pic.box(620, 190, 150, 70, ["refused,", "with the place"], "red")
pic.line((232, 80), (326, 135), color="dark")
pic.line((232, 220), (326, 168), color="dark")
pic.line((512, 135), (616, 85), color="green")
pic.line((512, 168), (616, 220), color="red")
pic.save("trust.svg")
