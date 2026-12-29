"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 428, "Who does what",
              "Four columns: your own computer, a rented server, a managed service, a function without a server. Five layers, from top "
              "to bottom: accounts and data, your program, the software below it, the operating system, and machine, power and building. "
              "On your own computer, all layers are yours. On a rented server, the provider runs the lowest layer. For a managed service, "
              "the provider runs everything but your accounts and data. For a function, your program is yours too. "
              "Accounts and data stay with you in every column.")

columns = [("Your own", "computer"), ("Rented", "server"), ("Managed", "service"), ("Function", "without a server")]
layers = [("Accounts, data", "", "yyyy"),
          ("Your program", "", "yy-y"),
          ("Software below it:", "database, Python", "yypp"),
          ("Operating system,", "updates", "yypp"),
          ("Machine, power,", "building", "yppp")]
for i, lines in enumerate(columns):
    for j, line in enumerate(lines):
        pic.text(234 + i * 146, 24 + j * 19, line, size=15, bold=True)
for row, (first, second, who) in enumerate(layers):
    y = 58 + row * 62
    pic.text(76, y + (31 if not second else 22), first, size=14)
    if second:
        pic.text(76, y + 41, second, size=14)
    for i, letter in enumerate(who):
        if letter == "-":
            pic.box(166 + i * 146, y, 136, 54, ["none"], "white", dashed=True)
        else:
            pic.box(166 + i * 146, y, 136, 54, ["you"] if letter == "y" else ["provider"], "blue" if letter == "y" else "gray")
pic.text(76, 392, "You pay for", size=14, bold=True)
for i, lines in enumerate([("the device,", "once"), ("each hour,", "used or not"), ("each hour,", "at a higher price"), ("each call and", "its seconds")]):
    for j, line in enumerate(lines):
        pic.text(234 + i * 146, 392 + j * 18, line, size=14, italic=True)
pic.save("who-does-what.svg")
