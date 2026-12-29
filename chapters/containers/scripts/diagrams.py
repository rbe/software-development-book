"""Draws the diagram of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 440, "The layers of two images",
              "On the left the build stage, from bottom to top: Debian with Go, 902 MB; go.mod and go.sum; the downloaded packages; "
              "the source code; the finished program. If a line of the source changes, the lower three layers come from the cache, and "
              "the source and everything above it are made again. On the right the delivered image: a small base of 3.4 MB and aimeed "
              "with 23.6 MB, copied from the build stage. On top of it lies the layer of a container, which is deleted with it.")

pic.text(200, 26, "Build stage: 1.6 GB, stays at home", size=16, bold=True)
left = [("Program aimeed", "RUN go build ...", "yellow"),
        ("Source code", "COPY . .", "yellow"),
        ("Packages, 460 MB", "RUN go mod download", "green"),
        ("go.mod, go.sum", "COPY go.mod go.sum ./", "green"),
        ("Debian and Go, 902 MB", "FROM ...golang:1.26.12-trixie", "green")]
for i, (name, step, color) in enumerate(left):
    pic.box(94, 44 + i * 70, 240, 62, [name, step], color)
pic.text(44, 106, "new after", size=14, italic=True)
pic.text(44, 124, "a change", size=14, italic=True)
pic.text(44, 290, "from the", size=14, italic=True)
pic.text(44, 308, "cache", size=14, italic=True)
pic.line((12, 180), (346, 180), color="red", dashed=True, arrow=False)

pic.text(586, 26, "Image aimee: 27 MB, is delivered", size=16, bold=True)
pic.box(466, 184, 240, 62, ["Layer of the container", "deleted with it"], "gray", dashed=True)
pic.box(466, 254, 240, 62, ["Program aimeed, 23.6 MB", "COPY --from=build"], "yellow")
pic.box(466, 324, 240, 62, ["Base, 3.4 MB", "FROM ...static-debian13"], "green")
pic.line((334, 75), (400, 75), (400, 285), (464, 285))
pic.text(380, 420, "Each step makes a layer on top of the one before.", size=14, italic=True)
pic.save("layers.svg")
