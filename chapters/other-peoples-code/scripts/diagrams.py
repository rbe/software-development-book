"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 470, "What one library brings along",
              "The program aimee-import uses the package pdf, and pdf uses go-pdfium. go-pdfium brings four modules, "
              "and one of them, wazero, brings a fifth. These six are listed by go version -m. Below a dashed line stands what no list "
              "of Go shows: the file pdfium.wasm with 6 megabytes of translated C++, and in it FreeType, OpenJPEG, libjpeg-turbo, ICU and Abseil.")

pic.box(20, 16, 170, 56, ["aimee-import", "ours"], "blue")
pic.box(294, 16, 172, 56, ["pdf/pdf.go", "ours, the adapter"], "blue")
pic.box(556, 16, 184, 56, ["go-pdfium", "MIT, 39,000 lines"], "yellow")
pic.line((190, 44), (292, 44))
pic.line((466, 44), (554, 44))

pic.box(20, 130, 170, 60, ["wazero", "Apache 2.0, 67,000"], "yellow", size=14)
pic.box(206, 130, 170, 60, ["go-commons-pool", "Apache 2.0, 2,000"], "yellow", size=14)
pic.box(392, 130, 150, 60, ["uuid", "BSD, 1,300"], "yellow", size=14)
pic.box(556, 130, 150, 60, ["golang.org/x/text", "BSD, 4,000"], "yellow", size=14)
pic.box(20, 232, 170, 56, ["golang.org/x/sys", "BSD, 22,000"], "yellow", size=14)
for start, end in ((576, 105), (590, 291), (604, 467), (631, 631)):
    pic.line((start, 72), (end, 128))
pic.line((105, 190), (105, 230))

pic.line((10, 318), (750, 318), arrow=False, dashed=True, color="red")
pic.text(206, 264, "Up to here, go version -m lists everything.", size=14, italic=True, anchor="start")
pic.text(20, 342, "Below this line, no list of Go says anything.", size=14, italic=True, anchor="start", color="red")
pic.line((724, 72), (724, 358), color="red")
pic.box(556, 360, 184, 88, ["pdfium.wasm", "6 MB, translated", "from C++"], "red")
pic.box(20, 360, 96, 56, ["FreeType"], "red", size=14)
pic.box(126, 360, 96, 56, ["OpenJPEG"], "red", size=14)
pic.box(232, 360, 122, 56, ["libjpeg-turbo"], "red", size=14)
pic.box(364, 360, 64, 56, ["ICU"], "red", size=14)
pic.box(438, 360, 84, 56, ["Abseil"], "red", size=14)
pic.text(271, 440, "found by searching the file for their names", size=14, italic=True)
pic.line((556, 388), (524, 388), color="red")
pic.save("dependencies.svg")
