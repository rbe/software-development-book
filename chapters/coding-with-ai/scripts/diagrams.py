"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 372, "Request, result and check",
              "You write the specification and the tests. The AI gets only the specification and writes code. "
              "The code passes three gates: compiler, tests, review. What passes all three becomes a commit. "
              "From each gate a way leads back: to a new or smaller request, or to a better specification.")
pic.box(20, 30, 176, 84, ["Specification", "goal, material,", "acceptance"], "blue")
pic.box(20, 246, 176, 84, ["Your tests", "expected results,", "some kept back"], "blue")
pic.box(256, 30, 120, 84, ["AI", "writes code"], "yellow")
pic.raw('<rect x="236" y="196" width="374" height="150" rx="7" fill="#f1f5f9"/>')
pic.box(250, 246, 104, 84, ["Compiler", "form, types"], "white")
pic.box(376, 246, 104, 84, ["Tests", "results"], "white")
pic.box(502, 246, 94, 84, ["Review", "the rest"], "white")
pic.box(646, 246, 100, 84, ["Commit", "accepted"], "green")
pic.text(458, 222, "the check, which does not ask the AI", bold=True)
pic.line((108, 114), (108, 244))
pic.line((196, 72), (254, 72))
pic.line((302, 114), (302, 244))
pic.line((196, 306), (222, 306), arrow=False)
pic.line((222, 306), (222, 340), arrow=False)
pic.line((222, 340), (428, 340), arrow=False)
pic.line((428, 340), (428, 332))
pic.line((354, 288), (374, 288))
pic.line((480, 288), (500, 288))
pic.line((596, 288), (644, 288))
pic.line((560, 196), (560, 14), color="red", arrow=False, dashed=True)
pic.line((560, 14), (108, 14), color="red", arrow=False, dashed=True)
pic.line((108, 14), (108, 28), color="red", dashed=True)
pic.text(572, 84, "refused: ask again,", anchor="start", color="red")
pic.text(572, 104, "ask for less,", anchor="start", color="red")
pic.text(572, 124, "or say it better", anchor="start", color="red")
pic.save("request-and-check.svg")
