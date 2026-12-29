"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 430, "The way of an alarm",
              "Five stations from left to right: a fault in Aimee, the look from outside every 30 seconds, the rule that wants "
              "three bad looks in a row, the message to the telephone, and the human, who opens docs/alarms.md. The look, the rule "
              "and the sending of the message run on another computer than Aimee. Below each station stands how it can fail: nobody "
              "asks about this fault; the watching computer is off; the rule is too strict, or cries all the time; no network, or the "
              "message is sorted out as advertising; the human is asleep, or does not know what to do. At the bottom, an arrow leads from "
              "the look to the human: every morning the message that the alarm works, which goes the same way.")

pic.box(154, 34, 452, 146, [], "white", dashed=True)
pic.text(380, 56, "on another computer than Aimee", size=14, italic=True)
stations = [(12, "Fault", "Aimee", "red"), (164, "Look", "every 30 s", "blue"), (316, "Rule", "3 in a row", "blue"),
            (468, "Message", "POST", "blue"), (632, "Human", "alarms.md", "yellow")]
for x, name, what, color in stations:
    pic.box(x, 82, 116, 66, [name, what], color)
for x, end in ((128, 160), (280, 312), (432, 464), (584, 628)):
    pic.line((x, 115), (end, 115))

breaks = [(12, ["nobody asks", "about it"]), (164, ["this computer", "is off"]), (316, ["too strict, or", "always crying"]),
          (468, ["no network, or", "filtered out"]), (632, ["asleep, or does", "not know how"])]
pic.text(70, 212, "Can fail:", size=15, bold=True)
for x, lines in breaks:
    pic.box(x - 6, 226, 128, 58, lines, "red", bold=0, size=14)

pic.line((222, 340), (222, 290), arrow=False, color="green")
pic.line((222, 340), (690, 340), arrow=False, color="green")
pic.line((690, 340), (690, 290), color="green")
pic.text(456, 364, 'every morning, the same way: "The alarm works"', size=15, bold=True)
pic.text(456, 386, "If it does not come, one of the stations is broken.", size=14, italic=True)
pic.save("alarm-path.svg")
