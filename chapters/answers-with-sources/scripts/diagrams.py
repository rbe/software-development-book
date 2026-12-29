"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 372, "The path of an answer",
              "A question goes to the model, which may write a query with dates. The parser checks the query. The search chooses "
              "at most five notes of the person who asks. The model gets the question and these notes and writes a draft with quotes. "
              "Ordinary code checks whether each quote stands in a note that was sent. If one holds, the answer appears with "
              "its source, otherwise I don't know. If the model fails, the five notes still appear.")

pic.box(14, 30, 136, 62, ["Question"], "blue")
pic.box(206, 30, 164, 62, ["Model", "writes a query"], "yellow")
pic.box(426, 30, 150, 62, ["Parser", "date and form?"], "green")
pic.line((150, 61), (204, 61))
pic.line((370, 61), (424, 61))

pic.box(14, 150, 200, 76, ["Search", "only my notes,", "at most five"], "green")
pic.box(270, 150, 180, 76, ["Model", "writes a draft", "with quotes"], "yellow")
pic.box(506, 150, 240, 76, ["Check", "Was this note sent?", "Does the quote stand in it?"], "green")
pic.line((82, 92), (82, 148))
pic.line((501, 92), (501, 121), (164, 121), (164, 148))
pic.line((214, 188), (268, 188))
pic.line((450, 188), (504, 188))

pic.box(14, 290, 200, 62, ["The five notes", "in every case"], "blue")
pic.box(270, 290, 180, 62, ["I don't know"], "blue")
pic.box(506, 290, 240, 62, ["Answer", "with note and quote"], "blue")
pic.line((114, 226), (114, 288))
pic.line((560, 226), (560, 256), (360, 256), (360, 288))
pic.line((660, 226), (660, 288))
pic.text(460, 274, "nothing holds", size=14, italic=True)
pic.text(640, 270, "one holds", size=14, italic=True, anchor="end")
pic.save("answer-path.svg")
