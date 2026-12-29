"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 400, "The choice of the next token",
              "The text 'The main water valve is behind the' goes into the model. The model gives every token of its list a probability: "
              "kitchen 9.3 percent, main 4.6, front 3.4, left 2.4, washing 0.4, and all others together 79.9. "
              "One token is drawn by lot, here kitchen. It is added to the text, and everything starts again with the longer text.")

pic.box(20, 40, 210, 92, ["The text so far", "The main water valve", "is behind the"], "blue")
pic.box(20, 206, 210, 92, ["Model", "reads all tokens,", "calculates once"], "yellow")
pic.line((125, 132), (125, 204))

pic.raw('<rect x="270" y="40" width="270" height="258" rx="7" fill="#f1f5f9"/>')
pic.text(405, 66, "Probability of each token", bold=True)
rows = [("kitchen", 9.3), ("main", 4.6), ("front", 3.4), ("left", 2.4), ("washing", 0.4)]
for i, (word, percent) in enumerate(rows):
    y = 100 + i * 32
    pic.text(350, y, word, anchor="end")
    color = ("#e3f1e5", "#2f6b3a") if i == 0 else ("#e0ecf8", "#1d4e89")
    pic.raw(f'<rect x="360" y="{y - 14}" width="{percent * 11:.0f}" height="18" fill="{color[0]}" stroke="{color[1]}" stroke-width="1.5"/>')
    pic.text(370 + percent * 11, y, f"{percent} %", anchor="start")
pic.text(405, 272, "all 151,931 others: 79.9 %", italic=True)
pic.line((230, 252), (268, 252))

pic.box(580, 206, 160, 92, ["Draw by lot", "temperature 0:", "take the first"], "yellow")
pic.line((540, 252), (578, 252))
pic.box(580, 40, 160, 92, ["kitchen", "one token more"], "green")
pic.line((660, 206), (660, 134))
pic.line((660, 40), (660, 18), (125, 18), (125, 38))
pic.text(380, 336, "Nowhere in this circle does anybody ask whether the sentence is true.", bold=True)
pic.text(380, 364, "It ends when the token for \"end\" is drawn, or at a limit.", italic=True)
pic.save("next-token.svg")
