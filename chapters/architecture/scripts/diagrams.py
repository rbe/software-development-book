"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 420, "Aimee in three architectures",
              "Three drawings side by side with the same parts: pages, rules for notes, and database. In layers, the "
              "pages use the rules and the rules use the database, all arrows lead down. With ports and adapters, the rules stand "
              "in the middle and both the pages and the database point at them. As services, each part is a program of its "
              "own with its own database, and they talk over the network, drawn as dashed lines.")
for x, title, sub in ((130, "Layers", "each uses the one below"), (380, "Ports and adapters", "all look at the middle"),
                      (630, "Services", "several programs")):
    pic.text(x, 28, title, size=16, bold=True)
    pic.text(x, 48, sub, size=12)
for x in (255, 505):
    pic.line((x, 20), (x, 400), arrow=False, width=1)

pic.box(40, 80, 180, 56, ["pages"], "yellow")
pic.box(40, 200, 180, 56, ["rules for notes"], "green")
pic.box(40, 320, 180, 56, ["database"], "blue")
pic.line((130, 136), (130, 198))
pic.line((130, 256), (130, 318))

pic.box(290, 80, 180, 56, ["pages"], "yellow")
pic.box(290, 200, 180, 56, ["rules for notes"], "green")
pic.box(290, 320, 180, 56, ["database"], "blue")
pic.line((380, 136), (380, 198))
pic.line((380, 320), (380, 258))

pic.box(540, 80, 180, 56, ["pages"], "yellow")
pic.box(525, 200, 100, 56, ["search"], "green")
pic.box(640, 200, 100, 56, ["login"], "green")
pic.box(525, 320, 100, 56, ["database"], "blue")
pic.box(640, 320, 100, 56, ["database"], "blue")
pic.line((590, 136), (577, 198), dashed=True)
pic.line((670, 136), (686, 198), dashed=True)
pic.line((575, 256), (575, 318))
pic.line((690, 256), (690, 318))
pic.save("architecture-patterns.svg")
