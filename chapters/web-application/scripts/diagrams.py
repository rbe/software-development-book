"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 440, "Browser and server",
              "On the left the browser, on a computer that you do not control: the page from HTML, its look from CSS, search.js, which may run "
              "or not, and the form. On the right the server, your computer: guard, routes, templates and the database. "
              "HTML, CSS and JavaScript are stored on the server and sent to the browser. Back come addresses and forms, "
              "and all of them are claims that the server checks.")
pic.raw('<rect x="10" y="10" width="290" height="420" rx="7" fill="#e0ecf8"/>')
pic.text(155, 36, "Browser", bold=True)
pic.text(155, 56, "their computer, their rules", size=14, italic=True)
pic.raw('<rect x="460" y="10" width="290" height="420" rx="7" fill="#e3f1e5"/>')
pic.text(605, 36, "Server", bold=True)
pic.text(605, 56, "your computer, your rules", size=14, italic=True)
for i, (name, detail) in enumerate((("Page, as a DOM", "from HTML"), ("Look", "from style.css"),
                                    ("search.js", "runs here, or is changed, or not"), ("Form", "filled in, or made up"))):
    pic.box(30, 72 + i * 88, 250, 66, [name, detail], "white")
for i, (name, detail) in enumerate((("Guard", "web.go: address, origin"), ("Routes", "web.go: who answers what"),
                                    ("Pages and forms", "pages.go, templates"), ("Notes", "store, SQLite"))):
    pic.box(480, 72 + i * 88, 250, 66, [name, detail], "white")
    if i:
        pic.line((605, 50 + i * 88), (605, 70 + i * 88))
pic.line((300, 105), (478, 105), color="red")
pic.text(380, 78, "address, form:", size=14)
pic.text(380, 95, "only claims", size=14)
pic.line((480, 281), (302, 281), color="green")
pic.text(380, 236, "HTML, style.css,", size=14)
pic.text(380, 253, "search.js, JSON:", size=14)
pic.text(380, 270, "only text on its way", size=14)
pic.save("browser-and-server.svg")
