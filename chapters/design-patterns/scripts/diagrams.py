"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 380, "One type, three ways to search",
              "At the top, the pages and the interface for programs. Both lead down to the function type search.Way: "
              "a query goes in, hits come out. From below, three ways to search lead up to it: best hits first and "
              "newest notes first exist, search by meaning is dashed because it comes in part III. The first two lead "
              "on to a shared function that reads the query and asks the store, the third would ask a model.")
pic.box(130, 20, 200, 50, ["Pages"], "yellow")
pic.box(430, 20, 200, 50, ["JSON interface"], "yellow")
pic.box(220, 120, 320, 62, ["search.Way", "a query goes in, hits come out"], "white")
pic.line((230, 70), (310, 118))
pic.line((530, 70), (450, 118))
pic.box(30, 240, 200, 50, ["Best"], "green")
pic.box(280, 240, 200, 50, ["Newest"], "green")
pic.box(530, 240, 200, 50, ["by meaning"], "gray", dashed=True)
pic.line((130, 240), (290, 184), color="green")
pic.line((380, 240), (380, 184), color="green")
pic.line((630, 240), (470, 184), color="green", dashed=True)
pic.box(30, 325, 450, 40, ["query language and store"], "blue")
pic.box(530, 325, 200, 40, ["a model"], "gray", dashed=True)
pic.line((130, 290), (130, 323))
pic.line((380, 290), (380, 323))
pic.line((630, 290), (630, 323), dashed=True)
pic.save("strategy.svg")
