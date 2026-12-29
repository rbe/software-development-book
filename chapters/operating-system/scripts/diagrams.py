"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 400, "A system call crosses the border",
              "Above the dashed border, three programs, title.py, title-go and title-rs, each a process with the rights of the user you. "
              "All three send the same system call openat across the border. Below it, the kernel compares the user of the process with the "
              "rights of the file. It answers with a number for the open file or with the error EACCES. Only the kernel reaches the disk.")
pic.raw('<rect x="10" y="10" width="740" height="150" rx="7" fill="#f1f5f9"/>')
pic.text(24, 34, "Programs", bold=True, anchor="start")
pic.box(40, 50, 180, 62, ["title.py", "process of you"], "blue")
pic.box(290, 50, 180, 62, ["title-go", "process of you"], "blue")
pic.box(540, 50, 180, 62, ["title-rs", "process of you"], "blue")
pic.line((10, 172), (750, 172), arrow=False, dashed=True, color="red")
pic.raw('<rect x="10" y="184" width="740" height="206" rx="7" fill="#f1f5f9"/>')
pic.text(24, 208, "Kernel", bold=True, anchor="start")
pic.box(200, 226, 360, 62, ["Check", "Who is asking? What may this user do here?"], "yellow")
pic.box(290, 336, 180, 44, ["Disk"], "green")
pic.line((130, 112), (250, 224))
pic.line((360, 112), (360, 224))
pic.line((630, 112), (510, 224))
pic.line((410, 224), (410, 114), color="green")
pic.line((380, 288), (380, 334))
pic.text(24, 142, "openat(file)", size=14, anchor="start")
pic.text(420, 142, "3, or EACCES", size=14, anchor="start", color="green")
pic.save("system-call.svg")

pic = Drawing(760, 250, "The rights of a folder",
              "The line drwxr-x--- you aimee, taken apart. d: it is a folder. rwx: the owner, you, may list, change and pass through. "
              "r-x: the group, aimee, may list and pass through. Three dashes: all others may do nothing.")
pic.box(30, 20, 60, 50, ["d"], "gray", size=20)
pic.box(110, 20, 140, 50, ["r w x"], "blue", size=20)
pic.box(270, 20, 140, 50, ["r - x"], "green", size=20)
pic.box(430, 20, 140, 50, ["- - -"], "red", size=20)
pic.box(600, 20, 60, 50, ["you"], "blue")
pic.box(670, 20, 70, 50, ["aimee"], "green")
for x, first, second, third in ((180, "owner", "4 + 2 + 1 = 7", "everything"), (340, "group", "4 + 0 + 1 = 5", "list, pass through"),
                                (500, "all others", "0", "nothing")):
    pic.line((x, 72), (x, 108), arrow=False)
    pic.text(x, 130, first, bold=True)
    pic.text(x, 154, second)
    pic.text(x, 178, third, size=14, italic=True)
pic.line((60, 72), (60, 108), arrow=False)
pic.text(60, 130, "folder", bold=True)
pic.text(340, 224, "r = 4 list, w = 2 change, x = 1 pass through", size=15)
pic.save("folder-rights.svg")
