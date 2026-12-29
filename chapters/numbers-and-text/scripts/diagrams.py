"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 330, "One byte, three readings",
              "The eight bits 0 1 0 0 1 1 0 1 with the place values 128, 64, 32, 16, 8, 4, 2 and 1. "
              "Read as a number they are 77, as a character the letter M, as a brightness a dark gray.")
for place, bit in enumerate("01001101"):
    x = 140 + place * 60
    pic.text(x + 30, 34, str(128 >> place), size=14)
    pic.box(x, 46, 60, 54, bit, "blue" if bit == "1" else "gray", size=20, rx=0)
pic.text(70, 34, "worth", size=14, italic=True)
pic.text(70, 79, "one byte", bold=True)
for x, label, color in ((60, "as a number", "yellow"), (290, "as a character", "green"), (520, "as a brightness", "gray")):
    pic.line((380, 100), (380, 130), (x + 90, 130), (x + 90, 186))
    pic.box(x, 188, 180, 100, "", color)
    pic.text(x + 90, 312, label, size=14, italic=True)
pic.text(150, 232, "77", size=26, bold=True)
pic.text(150, 264, "64 + 8 + 4 + 1", size=14)
pic.text(380, 232, "M", size=26, bold=True)
pic.text(380, 264, "U+004D", size=14)
pic.raw('<rect x="532" y="200" width="156" height="76" fill="#4d4d4d"/>')
pic.save("one-byte.svg")

pic = Drawing(760, 330, "The same bytes, read in two ways",
              "The word Müller has six characters. In UTF-8 they become seven bytes: 4d, c3 bc for the ü, 6c, 6c, 65, 72. "
              "Read as UTF-8, they are Müller again. Read as Windows-1252, every byte becomes one character: MÃ¼ller.")
START, WIDTH = 210, 74
pic.text(100, 63, "written as UTF-8", bold=True)
pic.text(100, 170, "in the file", bold=True)
pic.text(100, 278, "read as", bold=True)
pic.text(100, 298, "Windows-1252", bold=True)
place = 0
for char in "Müller":
    size = len(char.encode("utf-8"))
    x = START + place * WIDTH
    pic.box(x + 4, 32, size * WIDTH - 8, 52, char, "yellow" if size == 2 else "green", size=20)
    for step in range(size):
        middle = x + step * WIDTH + WIDTH / 2
        pic.line((middle, 84), (middle, 138))
    place += size
for place, byte in enumerate("Müller".encode("utf-8")):
    x = START + place * WIDTH
    special = byte > 127
    pic.box(x + 4, 140, WIDTH - 8, 52, f"{byte:02x}", "yellow" if special else "blue", size=17)
    pic.line((x + WIDTH / 2, 192), (x + WIDTH / 2, 246), color="red" if special else "dark")
    pic.box(x + 4, 248, WIDTH - 8, 52, bytes([byte]).decode("cp1252"), "red" if special else "green", size=20)
pic.save("two-readings.svg")
