"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 456, "Three ways to the processor",
              "Go, Rust and C: the compiler writes machine code into a file before the start, and the processor carries it out. "
              "Python: the source code becomes bytecode when the program runs, and a virtual machine carries out the bytecode. "
              "JavaScript in Node: the same, but a JIT compiler turns the functions that are used often into machine code.")
pic.raw('<rect x="10" y="10" width="330" height="436" rx="7" fill="#f1f5f9"/>')
pic.raw('<rect x="350" y="10" width="400" height="436" rx="7" fill="#f1f5f9"/>')
pic.text(175, 34, "before the start", italic=True)
pic.text(550, 34, "while the program runs", italic=True)

pic.text(24, 68, "Compiler: Go, Rust, C", bold=True, anchor="start")
pic.box(24, 80, 90, 56, ["source", "code"], "blue", bold=2)
pic.box(134, 80, 90, 56, "compiler", "yellow")
pic.box(244, 80, 86, 56, ["machine", "code"], "green", bold=2)
pic.box(636, 80, 100, 56, "processor", "gray")
pic.line((114, 108), (132, 108))
pic.line((224, 108), (242, 108))
pic.line((330, 108), (634, 108))

pic.text(24, 178, "Interpreter: Python", bold=True, anchor="start")
pic.box(24, 190, 90, 56, ["source", "code"], "blue", bold=2)
pic.box(364, 190, 96, 56, "bytecode", "blue")
pic.box(476, 190, 144, 56, ["virtual machine", "reads each step"], "yellow", size=14)
pic.box(636, 190, 100, 56, "processor", "gray")
pic.line((114, 218), (362, 218))
pic.line((460, 218), (474, 218))
pic.line((620, 218), (634, 218))

pic.text(24, 288, "JIT: JavaScript in Node", bold=True, anchor="start")
pic.box(24, 300, 90, 56, ["source", "code"], "blue", bold=2)
pic.box(364, 300, 96, 56, "bytecode", "blue")
pic.box(476, 300, 144, 50, ["virtual machine", "counts the calls"], "yellow", size=14)
pic.box(364, 390, 96, 46, ["JIT", "compiler"], "yellow", bold=2, size=13)
pic.box(476, 390, 144, 46, ["machine code", "of busy functions"], "green", size=14)
pic.box(636, 300, 100, 136, "processor", "gray")
pic.line((114, 328), (362, 328))
pic.line((460, 325), (474, 325))
pic.line((620, 325), (634, 325))
pic.line((412, 356), (412, 388))
pic.line((460, 413), (474, 413))
pic.line((620, 413), (634, 413))
pic.save("compilation.svg")

pic = Drawing(760, 236, "What make knows about Aimee",
              "The goal all needs bin/aimee-query and bin/split. bin/aimee-query needs go.mod and the Go files, "
              "bin/split needs splitter/split.rs. After a change in split.rs, only bin/split is built again.")
pic.box(14, 24, 214, 68, ["go.mod, query/*.go,", "cmd/aimee-query/*.go"], "blue", bold=0)
pic.box(14, 144, 214, 68, ["splitter/split.rs", "changed just now"], "red")
pic.box(300, 24, 180, 68, ["bin/aimee-query", "newer than its sources"], "green")
pic.box(300, 144, 180, 68, ["bin/split", "older: build again"], "red")
pic.box(560, 84, 80, 68, "all", "gray")
pic.box(676, 84, 70, 68, "test", "gray")
pic.line((228, 58), (298, 58))
pic.line((228, 178), (298, 178), color="red")
pic.line((480, 58), (558, 104))
pic.line((480, 178), (558, 132), color="red")
pic.line((640, 118), (674, 118))
pic.save("build-graph.svg")
