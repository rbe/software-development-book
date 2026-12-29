"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 430, "The same task as a description and as steps",
              "On the left the description: two notes are related if they mention the same topic. A search engine that somebody else wrote, "
              "SQLite or Prolog, finds the steps. On the right the steps of the Python program: sort the notes by topic, go through the topics, "
              "pair every two notes, drop doubles, sort. Both sides lead to the same seven pairs.")
pic.text(190, 30, "What", size=18, bold=True)
pic.text(570, 30, "How", size=18, bold=True)
pic.box(30, 48, 320, 96, ["Two notes are related", "if they mention the same topic", "and are not the same note."], "blue")
pic.box(30, 208, 320, 72, ["SQLite or Prolog", "finds steps that lead there"], "gray", dashed=True)
pic.line((190, 146), (190, 205))
STEPS = ["1. Collect the notes of each topic", "2. Go through the topics", "3. Pair every two notes of a topic", "4. Drop what is there already", "5. Sort the pairs"]
for number, step in enumerate(STEPS):
    y = 48 + number * 53
    pic.box(410, y, 320, 31, step, "yellow", bold=0)
    if number:
        pic.line((570, y - 21), (570, y - 1))
pic.box(230, 350, 300, 52, "The same seven pairs", "green")
pic.line((190, 282), (190, 376), (227, 376))
pic.line((570, 293), (570, 322), (460, 322), (460, 347))
pic.save("what-and-how.svg")

pic = Drawing(760, 380, "How Prolog searches for the notes related to heating",
              "A tree. At the top the question related(heating, Other). Below it three branches, one for each topic of the note heating: valve, cellar, paint. "
              "Under each topic stand the notes that mention it. The note heating itself is crossed out three times. "
              "What remains is main_valve once and hall_paint twice. The leaves are visited from left to right.")
pic.box(250, 16, 260, 44, "related(heating, Other)", "blue")
TOPICS = [("valve", ["heating", "main_valve"], 0), ("cellar", ["heating", "hall_paint"], 1), ("paint", ["heating", "hall_paint"], 1)]
for number, (topic, notes, _) in enumerate(TOPICS):
    middle = 130 + number * 250
    pic.line((380, 62), (middle, 117))
    pic.box(middle - 75, 120, 150, 42, f"Topic = {topic}", "gray")
    for place, note in enumerate(notes):
        x = middle - 60 + place * 120
        pic.line((middle, 164), (x, 217))
        pic.box(x - 56, 220, 112, 40, note, "red" if note == "heating" else "green", bold=0)
        if note == "heating":
            pic.cross(x, 284)
        else:
            pic.text(x, 290, f"answer {number + 1}", size=14, bold=True)
pic.line((70, 335), (690, 335), dashed=True)
pic.text(380, 362, "order of the search", size=14, italic=True)
pic.save("search-tree.svg")
