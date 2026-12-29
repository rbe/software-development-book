"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 400, "The agent loop",
              "Task and rules go to the model. The model asks for a tool by a piece of text. The program checks the request: "
              "is there such a tool, is the path allowed, are steps left, does a person agree? Only then the tool runs: read a file, "
              "write one named file, or run the tests inside a fence. The result goes back to the model as text. "
              "The loop ends with an answer or when no steps are left, and a person accepts or refuses the work.")

pic.box(14, 30, 142, 76, ["Task, rules", "written by you"], "blue")
pic.box(214, 30, 150, 76, ["Model", "writes text,", "nothing else"], "yellow")
pic.box(596, 30, 150, 76, ["Answer", "you accept", "or refuse it"], "blue")
pic.line((156, 68), (212, 68))
pic.line((364, 56), (594, 56))
pic.text(479, 46, "no more requests", size=14, italic=True)

pic.box(214, 172, 236, 122, ["Program", "Does this tool exist?", "Is the path allowed?", "Are steps left?", "Does a person agree?"], "green")
pic.line((262, 106), (262, 170))
pic.text(254, 144, "request, in JSON", size=14, italic=True, anchor="end")
pic.line((412, 172), (412, 92), (366, 92))
pic.text(424, 144, "result, or the reason for a no", size=14, italic=True, anchor="start")

pic.box(520, 172, 226, 40, ["read files of one folder"], "gray", bold=0)
pic.box(520, 222, 226, 40, ["write one named file"], "gray", bold=0)
pic.raw('<rect x="508" y="276" width="244" height="86" rx="7" fill="none" stroke="#2f6b3a" stroke-width="2.5" stroke-dasharray="7 5"/>')
pic.box(520, 288, 226, 40, ["run the tests"], "gray", bold=0)
pic.text(630, 350, "fence: no home folder, no network", size=13, italic=True)
pic.line((450, 192), (518, 192), both=True)
pic.line((450, 242), (518, 242), both=True)
pic.line((450, 280), (478, 280), (478, 308), (518, 308), both=True)

pic.box(14, 322, 236, 60, ["Everything else", "there is no tool for it"], "red")
pic.line((262, 294), (262, 352), (252, 352), color="red", dashed=True)
pic.save("agent-loop.svg")
