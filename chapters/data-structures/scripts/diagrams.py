"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 330, "From the word to the notes",
              "On the left the words of the index: café, river, terrace, water. An arrow leads from terrace to a set of three "
              "file names, and from café to a set of two. The other notes of the collection stand on the right in gray, and nothing leads to them.")
pic.text(80, 28, "words", bold=True)
pic.text(330, 28, "names of the notes", bold=True)
pic.text(640, 28, "the other notes", bold=True)
for place, (word, color) in enumerate([("café", "blue"), ("river", "gray"), ("terrace", "green"), ("water", "gray")]):
    pic.box(20, 50 + place * 66, 120, 44, word, color)
pic.box(210, 44, 250, 64, ["2026-03-04-cafe-lyon.txt", "2026-06-11-roof-cafe.txt"], "blue", bold=0, size=14)
pic.box(210, 172, 250, 84, ["2026-01-25-winter-terrace.txt", "2026-05-23-terrace-boards.txt", "2026-06-11-roof-cafe.txt"],
        "green", bold=0, size=14)
pic.line((142, 72), (206, 74))
pic.line((142, 204), (206, 210))
for row in range(6):
    for column in range(6):
        pic.box(535 + column * 36, 50 + row * 42, 26, 32, "", "gray", rx=3)
pic.text(640, 318, "not opened for this search", size=13, italic=True)
pic.save("index.svg")

pic = Drawing(760, 372, "A hash table with eight buckets",
              "The key hail goes through the hash function, which gives 414. The remainder when divided by 8 is 6, so an arrow "
              "leads to bucket 6, where hail and frost lie together. Bucket 3 holds pears and spare. Buckets 0, 4 and 5 are empty.")
pic.box(14, 224, 90, 44, "hail", "green")
pic.box(150, 214, 170, 64, ["hash function", "414, 414 % 8 = 6"], "yellow", size=14)
pic.line((106, 246), (146, 246))
pic.text(480, 26, "buckets", bold=True)
contents = [[], ["peas: 12"], ["rain: 210"], ["pears: 9", "spare: 1"], [], [], ["hail: 3", "frost: 48"], ["snow: 31"]]
for number, pairs in enumerate(contents):
    y = 40 + number * 40
    pic.box(400, y, 44, 34, str(number), "green" if number == 6 else "gray", rx=3)
    for place, pair in enumerate(pairs):
        pic.box(456 + place * 140, y, 130, 34, pair, "red" if len(pairs) > 1 else "blue", bold=0, size=14, rx=3)
pic.line((322, 246), (360, 246), (360, 297), (396, 297))
pic.save("hash-table.svg")

pic = Drawing(760, 400, "The same seven words in two search trees",
              "On the left a balanced tree: hail at the top, dew and rain below it, then beans, frost, peas and snow. On the right "
              "the words were inserted in alphabetical order: beans at the top, and each further word to the right below the one before it, seven rows deep.")
pic.text(190, 28, "inserted in mixed order", bold=True)
pic.text(590, 28, "inserted in sorted order", bold=True)
places = {"hail": (190, 64), "dew": (95, 154), "rain": (285, 154),
          "beans": (48, 244), "frost": (142, 244), "peas": (238, 244), "snow": (332, 244)}
for parent, child in (("hail", "dew"), ("hail", "rain"), ("dew", "beans"), ("dew", "frost"), ("rain", "peas"), ("rain", "snow")):
    (x1, y1), (x2, y2) = places[parent], places[child]
    pic.line((x1, y1 + 38), (x2, y2 - 3))
for word, (x, y) in places.items():
    pic.box(x - 38, y, 76, 36, word, "green")
pic.text(190, 320, "at most 3 looks", size=14, italic=True)
for row, word in enumerate(sorted(places)):
    x, y = 420 + row * 42, 44 + row * 52
    if row:
        pic.line((x + 17, y - 23), (x + 17, y - 3))
    pic.box(x, y, 76, 27, word, "red")
pic.text(480, 350, "up to 7 looks", size=14, italic=True)
pic.save("balanced-tree.svg")
