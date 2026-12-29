"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 478, "Where foreign data enters Aimee",
              "In the middle a dashed red frame, the trust boundary of Aimee. Six senders stand outside, and each arrow ends at a check "
              "on the frame: browser and programs at login and size, the folder of notes at links stay inside, a file to import at the fence, "
              "another website at the origin, another device at the key, and the login service at signature and audience. "
              "Below the checks, inside, the core names an owner in every question, and the database answers only for this owner.")

pic.raw('<rect x="250" y="34" width="260" height="428" rx="10" fill="none" stroke="#9b2c1f" stroke-width="3" stroke-dasharray="9 6"/>')
pic.text(380, 22, "trust boundary", size=15, italic=True, color="red")


def door(row, sender, check, right=False):
    """A sender outside, with its arrow to the check that waits on the boundary."""
    y = 56 + row * 84
    pic.box(566 if right else 14, y, 180, 60, sender, "yellow", size=14)
    pic.box(392 if right else 236, y, 132, 60, check, "white", bold=0, size=14)
    pic.line((566 if right else 194, y + 30), (526 if right else 234, y + 30), color="red")


door(0, ["browser, programs", "forms, cookies, JSON"], ["login, size"])
door(1, ["folder of notes", "files and links"], ["links stay", "inside"])
door(2, ["file to import", "PDF, calendar"], ["fence, limits"])
door(0, ["another website", "sends requests"], ["origin, host"], right=True)
door(1, ["another device", "sends changes"], ["key"], right=True)
door(2, ["login service", "sends an ID token"], ["signature,", "audience"], right=True)
pic.line((380, 292), (380, 312))
pic.box(270, 314, 220, 56, ["core", "names an owner"], "green")
pic.line((380, 370), (380, 390))
pic.box(270, 392, 220, 56, ["database", "answers for this owner"], "green")
pic.save("trust.svg")
