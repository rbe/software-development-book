# Libraries, legacy code and open source

**Learning goal:** After this chapter you can find your way into a foreign project and decide about a foreign library with reasons.

**Prerequisites:** chapters @design-patterns and @debugging. Start with your state from chapter @distributed-systems, with the repaired `lexer.go` from chapter @debugging in it. You need Go, Delve and gcc, and Python for the exercise.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Delve 1.28.0, govulncheck 1.11.0, gcc 15.2 and Python 3.14.4, with one difference: the test machine could not reach `vuln.go.dev`, so govulncheck used a database built from the public repository behind that address, as of 16 December 2026. The answers of the AI come from Qwen3 4B on our own computer, on 29 December 2026. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## Forty thousand lines you did not write: read with a question

Renske keeps the papers of the Hilltop Observatory Club. The minutes of the autumn meeting have arrived as a PDF, like everything that people want to look finished. They ought to be in Aimee:

```console {os="Linux, macOS"}
$ bin/aimee-import notes samples/minutes.pdf
Not imported: minutes.pdf: no importer for ".pdf"
```

Writing one looks like an evening's work. It is not, as we will see. Somebody has surely done this already, and one command would fetch the result. A search finds `tabula`, a library for Go. It costs nothing, it is one line in `go.mod`, and it is 45,352 lines long.

Each library is a promise that *you* now have to keep. In a project of one, nobody else will notice when it breaks, or has a hole. An AI proposes a library in seconds, and does not mention what comes along. So this chapter is about judging what you cannot read completely.

### First try it, then ask

Commit what you have, make a branch with `git switch -c pdf`, and copy the folders `samples` and `choice` from `other-peoples-code` in the repository [software-development-examples](https://github.com/rbe/software-development-examples) into your `aimee`. They replace nothing. `choice/tabula` is a program of twenty lines around the library. The minutes come out well. `letter.pdf` holds a letter to the members, set by another program:

```console {os=all}
$ cd choice/tabula
$ go run . ../../samples/letter.pdf
...
TheofficeisopenonTuesdays. Itisdifficulttofind: the
secondstaircase, firstfloor, behindthecafé. Wewerein
Größenwahn for coffee and the baffling question of the
unofficialkey.
```

Aimee would find "coffee" and never "office". Now there is a question: *how does this library decide where a word ends?* With a question, you do not read forty thousand lines. You look for one.

### From the outside to the line

Go keeps the source of every library on your disk, and this prints where:

```console {os=all}
$ go list -m -f '{{.Dir}}' github.com/tsawler/tabula
/home/you/go/pkg/mod/github.com/tsawler/tabula@v1.6.14
```

Go there and look around in this order. Each step takes minutes:

| Look at | It tells you |
|---|---|
| README and `go doc .` | what it wants to be, and the function you call: `Text` |
| the names of the folders | a rough map: `font`, `layout`, `text`, but also `docx` and `xlsx` |
| the tests | what the authors thought of, with small examples |
| `git log`, `git blame` in the repository | who changed a line, when, and often why |

Documents about code age. The file `ARCHITECTURE.md` here still lists "Simple text extraction" as a task to do. So use them as a map, and believe the code.

Next, search for a word that must occur near the answer:

```console {os="Linux, macOS"}
$ grep -rn 'func.*Space' --include='*.go' .
...
./text/extractor.go:808:func (e *Extractor) shouldInsertSpaceSmart(frag, ...
```

That looks like a hit: 55 lines of careful reasoning about gaps between letters. Most people would now read them, and be wrong. Set a breakpoint first, as in chapter @debugging, in the folder `choice/tabula`:

```console {os=all}
$ dlv debug . -- ../../samples/letter.pdf
(dlv) break text/extractor.go:816
Command failed: could not find statement at .../text/extractor.go:816, ...
```

There is a statement in line 816. But the compiled program does not contain it, because nothing on our way calls this function, and the linker left it out. A search shows what *exists*. Only a run shows what *happens*. So follow the call from the outside: `Text` calls `nativePageText`, and that calls `assembleText`, in another file named `extractor.go`. There it is:

```go
			gap := frag.X - lastEndX
			if gap > frag.FontSize*0.3 {
				result.WriteString(" ")
			}
```

Now you know something that is in no README: this PDF contains no spaces. It says "put these letters here and those letters there", and the library has to guess. If the gap is wider than 0.3 of the font size, it writes a space. How wide are the gaps really?

```console {os=all}
(dlv) break tabula@v1.6.14/extractor.go:2066
(dlv) condition 1 frag.Text == "bull"
(dlv) continue
(dlv) print gap / frag.FontSize
0.41399999999999476
```

"bull" stands in the one line that came out right. For "Sisters.", in a glued line, the same way gives 0.181. In our font a space is 0.25 wide, and a line that has to be squeezed into the column makes it narrower. The proof is to switch the fault off: in a copy of the library with 0.15 in place of 0.3, every word of the letter stands alone. (`go mod edit -replace` makes Go use your copy.)

You have read three functions out of 45,352 lines, and you did not have to begin with the first file.

> **Remember:** Read foreign code with one question, from the outside to the line, and check with a run whether the line you found is the one that works.

## Choose a library

With that answer you could keep your own changed copy of tabula. Then it is yours: you must carry your change into every new version. Better to report it to the project, and to compare before you decide.

Ask an AI, and you get a choice without reasons. "Which Python library do I use to read the text of a PDF file?" Qwen3 4B answered:

> To read the text from a PDF file in Python, you can use the **`PyPDF2`** library. It's reliable and widely used for extracting text from PDFs.

It was. The last version of PyPDF2 is from 2022. Its own page on PyPI says that development continues under the name `pypdf` [1], and it has a known hole that will never be closed under the old name: a prepared file keeps it busy forever [2]. A model has read many years of advice, and most of it is old. So take the names from an AI if you like, and get the facts yourself.

### Library or framework

First, how much do you hand over? You call a **library**. A **framework** calls you: it has the main program, and you fill in the places it leaves open. Martin Fowler sees the key difference in this reversal, called *inversion of control* [3]. You have used frameworks already. `pytest` finds your `test_...` functions and calls them, and Go's HTTP server calls your handler.

A library can be hidden in one file. A framework gives your program its form, so you will hardly get rid of it. Choose it more slowly.

### Three candidates

These are the questions, with the answers for three Go libraries, each tried with the files in `samples`:

| | tabula 1.6.14 | go-fitz 1.28.3 | go-pdfium 1.22.0 |
|---|---|---|---|
| Does it do the task? | glues words | yes | yes |
| Is it alive? Last version | June 2026 | November 2026 | December 2026 |
| License | MIT | AGPL 3 | MIT, the engine Apache 2.0 |
| What does the work | Go | MuPDF, in C | PDFium, in C++, from Chrome |
| A fault in it can | stop Aimee | overwrite Aimee's memory | damage only its own memory |
| Costs | known holes, see below | a C compiler | a start of four seconds |

The first row counts most, and only your own files can answer it. Stars on GitHub answer another question. The fifth row needs a word. PDF files come from strangers, and code in C and C++ makes the mistakes of chapter @memory. go-pdfium brings its C++ translated to WebAssembly, a machine code for an invented processor that a Go library called wazero carries out. What runs there sees only the memory it is given.

For Aimee we take go-pdfium: right text, a license that leaves us free, and a fence. The price is honest too. It brings more than 130,000 lines of Go and six megabytes of C++ that we have not read. *Because* we have not read them, the fence decides.

### Put it behind an adapter

Now copy the folders `pdf` and `importer` and the files `go.mod`, `go.sum`, `Makefile` and `README.md`. This time old files are replaced, so look, as in section @copy-a-new-state-and-keep-your-own:

```console {os=all}
$ git diff --stat
 Makefile                  |  4 ++--
 README.md                 | 13 ++++++++----
 go.mod                    |  6 +++++-
 go.sum                    | 51 +++++++++++++++++++++++++++++++++++++++--------
 importer/importer.go      |  1 +
 importer/importer_test.go |  3 ++-
 6 files changed, 62 insertions(+), 16 deletions(-)
```

**What changed.** For a new kind of file, one line in the old code is not much. Read in this order:

| File | What it does |
|---|---|
| `importer/importer.go` | one more entry in the map of formats |
| `importer/pdf.go` | makes a note out of the text of a PDF (22 lines, new) |
| `pdf/pdf.go` | gets the text out of the file, behind a fence (104 lines, new) |
| `go.mod` | names the library, and what came along with it |

The rest of Aimee must not learn the name of the library. The package `pdf` has one public function, `Text(data []byte) (string, error)`, and is the only place that knows go-pdfium. Such a translator between a foreign interface and our own is an *adapter*, known from chapter @design-patterns. This is its most important part:

```go {file=pdf/pdf.go}
// start runs PDFium behind a fence: no files, no network, little memory.
func start(ctx context.Context) (pdfium.Pool, error) {
	return webassembly.Init(webassembly.Config{
		Context:  ctx,
		MaxTotal: 1,
		FSConfig: wazero.NewFSConfig(), // without this line it sees the whole disk
		RuntimeConfig: wazero.NewRuntimeConfig().
			WithCoreFeatures(api.CoreFeaturesV2 |
				experimental.CoreFeaturesExceptionHandling).
			WithCompilationCache(cache).
			WithMemoryLimitPages(memory / block).
			WithCloseOnContextDone(true),
	})
}
```

An empty `FSConfig` means no files. The default would be the whole disk; its README says so, in the middle of a long section. The memory ends at 256 MiB, and `ctx` stops everything after a minute. We tried it with a file of one megabyte that unpacks to a gigabyte: Aimee reports that the library gave up, and goes on.

The adapter also translates the errors, in `Text`:

```go {file=pdf/pdf.go}
	text, err := read(library, data)
	switch {
	case ctx.Err() != nil:
		return "", fmt.Errorf("not finished after %v", longest)
	case errors.Is(err, pdferrors.ErrPassword):
		return "", ErrLocked
	case errors.Is(err, pdferrors.ErrFormat):
		return "", ErrDamaged
```

PDFium's "3: incorrect format" becomes our "not a PDF file, or damaged". Nobody outside has to know a foreign error, and the next library will have others. Further down, one case is an error only for us: a file without any text gives `ErrNoText`, "no text in it, perhaps a scan". In `importer`, a new file `pdf.go` makes a note out of the text. `Import` itself stays as it is. The map of formats from chapter @design-patterns gets the one line it was made for:

```go {file=importer/importer.go}
var formats = map[string]format{
	".md":  text(one(Markdown)),
	".csv": text(CSV),
	".ics": text(ICS),
	".pdf": PDF, // bytes, not text
}
```

The line has no wrapper `text(...)`, because that accepts only UTF-8, and a PDF is not UTF-8. Now build and import:

```console {os="Linux, macOS"}
$ make
$ bin/aimee-import notes samples/minutes.pdf samples/letter.pdf samples/scan.pdf
minutes-of-the-autumn-meeting.txt
letter-to-the-members.txt
Not imported: scan.pdf: no text in it, perhaps a scan
```

The proof for the fence is a test that *wants* to break out. `TestFence` asks the library to open a file by its path, and must fail. The counter-check: delete the line with `FSConfig`, and `go test ./pdf` turns red with "the library can read" and the path.

## Package managers of the three languages

`go get` fetched all this. A **package manager** is a program that finds libraries, chooses versions, fetches them together with everything they need, and notes the result. Ubuntu's `apt` does it for a whole system. Each language has one for its projects:

| | Python | Go | Rust |
|---|---|---|---|
| Command | `pip install pypdf` | `go get MODULE@v1.22.0` | `cargo add caseless` |
| Where from | PyPI | the Git host of the project, through a proxy | crates.io |
| Your wishes | `requirements.txt` or `pyproject.toml` | `go.mod` | `Cargo.toml` |
| The exact result | `pip freeze`, if you save it | `go.mod`, with checksums in `go.sum` | `Cargo.lock` |
| `1.2.3` means | nothing else, written `==1.2.3` | at least this | 1.2.3 or newer, below 2 [4] |
| Show the tree | `pip show NAME` | `go mod graph` | `cargo tree` |

In Python, give each project a `venv` of its own, as in chapter @source-to-machine, or two projects will fight over one version.

Behind each wish stands a tree. Your splitter from chapter @faster names three libraries in its `Cargo.toml`. This is what `cargo tree` makes of them:

```console {os=all}
$ cd splitter
$ cargo tree
splitter v0.1.0 (/home/you/aimee/splitter)
├── caseless v0.2.2
│   └── unicode-normalization v0.1.24
│       └── tinyvec v1.13.3
├── unicode-normalization v0.1.24 (*)
└── unicode-properties v0.1.3
```

`tinyvec` is nobody's choice. It came along with a library of a library. (The star means "shown above already".)

Two libraries can want different versions of a third. go-pdfium asks for `golang.org/x/sys` 0.50.0, and `golang.org/x/crypto`, which hashes our passwords, for 0.51.0. Go takes 0.51.0, the lowest version that satisfies everybody, even if a newer one exists [5]. pip and cargo prefer the newest one that is allowed. That gives you repairs sooner, and surprises too, unless a file holds the versions fast.

The largest difference is hard to see. Fetching and building a Go module never runs its code. That is a declared goal of the Go project [6]. Cargo compiles and runs a file `build.rs` of a library before building it [7]. pip may run foreign code during the installation, unless you allow only ready-made packages with `--only-binary :all:` [8]. So with these two, trying a library out "just to look" already means trusting it.

### What came along?

`go.mod` lists what the whole project needs. What is really inside a finished program, you can ask the program itself:

```console {os="Linux, macOS"}
$ go version -m bin/aimee-import | grep dep
	dep	github.com/google/uuid	v1.6.0	...
	dep	github.com/jolestar/go-commons-pool/v2	v2.1.2	...
	dep	github.com/klippa-app/go-pdfium	v1.22.0	...
	dep	github.com/tetratelabs/wazero	v1.12.0	...
	dep	golang.org/x/sys	v0.51.0	...
	dep	golang.org/x/text	v0.45.0	...
```

You wanted one, and got six. `go list -deps ./cmd/aimeed` shows the counter-check: go-pdfium is not in the service, because the service does not import `importer`. A good border keeps libraries out, too.

![aimee-import uses pdf/pdf.go, and that uses go-pdfium. go-pdfium brings wazero, go-commons-pool, uuid and x/text, and wazero brings x/sys, each with license and number of lines. Below a dashed line: the file pdfium.wasm with FreeType, OpenJPEG, libjpeg-turbo, ICU and Abseil in it.](../images/dependencies.svg)
*Figure: You see only the topmost library when you choose. What stands below the dashed line appears in no list of Go, and it is the part that touches the strangers' files.*

## Versions, updates and the supply chain

A version number is a message from the author. **Semantic versioning** gives each of its three parts a meaning. In the words of the rules, by Tom Preston-Werner [9]:

| Part | Goes up | What you do |
|---|---|---|
| **2**.4.1 major | "when you make incompatible API changes" | read what changed, expect work |
| 2.**4**.1 minor | "when you add functionality in a backward compatible manner" | update, run the tests |
| 2.4.**1** patch | "when you make backward compatible bug fixes" | update soon, run the tests |

With a 0 in front, anything may change at any time. In 2022, PyPDF2 went from 2 to 3, and programs that had not fixed the version got this:

```text
DeprecationError: PdfFileReader is deprecated and was removed in PyPDF2 3.0.0.
Use PdfReader instead.
```

The number had announced it. But people assign the numbers, and what counts as "compatible" depends on what you used. go-pdfium 1.22.0 is a minor version, and yet it raised the line `go 1.26.0` in our `go.mod` to `go 1.26.7`. Your tests decide, as always.

### Holes in other people's code

A known hole gets a name such as `CVE-2026-56852`, so that everybody talks about the same one. Often it also gets a severity from 0 to 10, the CVSS score. The score rates the hole for the worst sensible case. It knows nothing about your program, so ask first: do I have this version, do I use this part, and can a stranger reach it? The chapter ["Vulnerabilities and Advisories"](https://github.com/rbe/security-book/blob/main/chapters/vulnerabilities/content/vulnerabilities.md) of the Security Book turns this into a decision of five minutes.

For Go, `govulncheck` answers the first two questions. In `choice/tabula`:

```console {os=all}
$ go install golang.org/x/vuln/cmd/govulncheck@latest
$ govulncheck .
...
Vulnerability #2: GO-2026-5970
    Infinite loop on invalid input in golang.org/x/text
    Found in: golang.org/x/text@v0.16.0
    Fixed in: golang.org/x/text@v0.39.0
    Example traces found:
      #1: main.go:13:53: tabula.main calls tabula.Extractor.Text,
          which eventually calls norm.Form.String
...
Your code is affected by 11 vulnerabilities from 2 modules.
```

It follows the calls. Eleven holes can be reached from our `main`; 36 others lie in code that we never call. Ten of the eleven come from a reader for web pages, which tabula brings because it can read those too. More features mean more surface. You do not have to wait for the author: `go get golang.org/x/text@latest` in *your* module, the same for `x/net` and `x/image`, and all eleven are gone.

For `./cmd/aimee-import`, govulncheck finds nothing that we call. Before you are pleased, look at the figure again. The tool knows Go modules. In May 2026, a hole in PDFium with a score of 8.8 became public, `CVE-2026-9958`: a prepared PDF could damage the memory. Chrome closed it in version 148.0.7778.216 [10]. govulncheck says nothing about PDFium at all. In the notes of go-pdfium you find that its file was built from version 8111, which is later. And its support policy says that a new PDFium comes as a new minor version. So that is what we have to watch, by hand. "No vulnerabilities found" means: none that this tool can see.

### The supply chain

The **supply chain** is everything through which foreign code reaches your program: authors, their accounts, repositories, package servers, build tools. Whoever wants to attack a hundred programs changes one library that all of them use. The Security Book calls this the detour through the supplier, in ["Understanding Common Attacks"](https://github.com/rbe/security-book/blob/main/chapters/common-attacks/content/common-attacks.md).

On 29 March 2024, Andres Freund reported such a detour. The package `xz`, which compresses files on many Linux systems, had been given a hidden back door in versions 5.6.0 and 5.6.1. A part of it was only in the finished archives and not in the public repository. Freund had not been looking for attackers: logins on a test system took 0.8 seconds in place of 0.3, and Freund wanted to know why [11].

You cannot rule this out. You can make it harder and notice it sooner:

- **Fewer.** What you do not have cannot be attacked. Ten lines of your own beat a library for ten lines.
- **Fixed.** Commit `go.sum` and `Cargo.lock`. With the checksums, nobody can exchange a version later without being noticed.
- **On purpose.** Update in small steps on a fixed day, look at the difference in `go.mod`, and run the tests. Close holes that concern you at once.
- **Fenced.** Assume that one of them is bad one day, and give it as little as possible.

## Licenses

Code belongs to those who wrote it. If a repository has no license, you may look at it, and nothing more: "nobody else can copy, distribute, or modify your work" [12]. A **license** is the text in which the authors allow others to use their work, and under which conditions. What follows is a map for programmers and no legal advice.

**Open source** means more than "I can see the code". The Open Source Initiative keeps a definition with ten points. Among them: everybody may pass the program on, get its source and change it, and no person and no purpose may be excluded [13]. "Free for non-commercial use" is therefore not open source.

| Kind | Examples | In short |
|---|---|---|
| permissive | MIT, BSD, Apache 2.0 | do what you like, but keep the notice with the names. Apache 2.0 adds rules on patents |
| copyleft | GPL | if you pass on a program with this code in it, all of it comes with source and under the same license |
| network copyleft | AGPL | the same, and it also counts if others use your changed version over a network |

**Copyleft** uses copyright to keep a program free for the next person too. Linux is the best-known program under such a license. The aim is a good one. It only has to fit yours. MuPDF, the engine of go-fitz, is under the AGPL, or under a paid license from its maker. As long as you alone run `aimee-import`, that changes little. But whoever passes it on would have to pass on everything in it under the terms of the AGPL. We want to decide about Aimee's license ourselves, so go-fitz was out.

Two attitudes stand behind this table. Richard Stallman began the GNU project in 1983, out of the conviction that whoever likes a program must be allowed to share it [14]. Copyleft is the tool for that, and Stallman speaks of *free software*, meaning freedom and not the price. Bruce Perens wrote down guidelines for the Linux distribution Debian in 1997, by which it could decide what to take in. They became the definition of *open source* a year later [15], a word that stresses the practical advantage. The licenses are largely the same. The question is what you want to achieve with yours.

Three habits save trouble later:

1. Look at the file `LICENSE` in the version you use, not at the badge on a page. Every yellow box in the figure was checked that way.
2. Check the ones below as well. One module under the AGPL, deep down in the tree, can bind the whole program.
3. When you pass on a program, include the notices. MIT and BSD ask for little, but they do ask for that.

If an AI writes a long, strangely specific piece of code, it may be somebody's. You cannot see its license, so search for a striking line before you publish.

## Legacy code: change it safely

The minutes contain a task: from January on, the club observes on Saturdays and no longer on Fridays, and Mr. Łukasik changes "the old program". It prints the evenings of a year on which the moon does not disturb. It is from 1994, has two letters as the only trace of its author, and nobody has touched it since, because it works.

A **legacy system** is software that somebody depends on and that nobody dares to change any more. Michael Feathers, who wrote a well-known book about it in 2004, has a shorter definition: "code without tests" [16]. By that measure, legacy code can be written this afternoon, also by an AI. Others find that too narrow. Nicolas Carlo, for example, calls it valuable code that you are afraid to change [16]. The two fit together, because a test is what helps against the fear.

Copy the folder `legacy` too. `nights.c` has 48 lines. Here is the middle:

```c {file=legacy/nights.c}
            if (n % 7 != 5)
                continue;
            if (m == 11 && d < 8)
                continue;
            age = (n * 100 - 127) % 2953;      /* moon */
```

The fifth day is Friday. And the next two lines? No observing in the first week of November, without a word why. Whoever tidies up would throw this out.

### Record what it does

First make it run, unchanged. Today's compiler refuses a `main` without a type. With `-std=gnu89` it follows the rules of that time:

```console {os=Linux}
$ gcc -std=gnu89 -o nights nights.c
$ ./nights 26 | head -n 2
16.01.26
13.02.26
```

Then write down what it does, for every year it can handle:

```console {os=Linux}
$ for y in $(seq 0 99); do ./nights $y; done > before.txt
$ wc -l before.txt
1738 before.txt
```

This is a **characterization test**, a term of Feathers: it records what a system does, not what it should do [17]. You have used one before it had a name: `compare.py` in chapter @clean-code asked the old and the new ranking the same thousands of questions. It is no proof of correctness. If the program has been wrong since 1994, the recording is wrong as well, and that is intended, because somebody may have got used to it.

### Tidy up, then change

Now two steps, never mixed. In the first, only the form changes: today's C, and the decision in a function of its own, `observing(y, m, d)`. The behavior must stay, so the recording must too:

```console {os=Linux}
$ gcc -Wall -o new nights_new.c
$ for y in $(seq 0 99); do ./new $y; done > after.txt
$ diff before.txt after.txt
```

Silence. (For this step, write `int weekday = 5;` in `nights_new.c`. The file already holds the next one.)

We gave the same task to Qwen3 4B: "Rewrite this old C program in modern, clean C. It must do exactly the same." It delivered good names, a comment for every step, and the assurance that the new version "does **exactly the same** as the original". It even kept November. The recording said: 3,380 evenings in place of 1,738, and not one in common. The old program skips the days *between* 500 and 2450. The model wrote:

```c {file=legacy/nights_ai.c}
            if (moon_age <= 500 || moon_age >= 2450) {
                continue;
            }
```

It had turned the condition around. The club would have invited its visitors to look at faint nebulae under a full moon.

Only now comes the change that was asked for, in one line. Put it back and record once more:

```c {file=legacy/nights_new.c}
    int weekday = y < 127 ? 5 : 6;      /* Friday, from 2027 on Saturday */
```

Predict which years differ now, and let `diff` show them:

```console {os=Linux}
$ diff before.txt after.txt | grep '^[<>]' | cut -c 9-10 | sort -u | tr '\n' ' '
27 28 29 30 31 ... 68 69
```

Exactly those from 2027 on, and no evening of the past has moved.

And November? Ask Aimee, which has known the minutes since this morning:

```console {os="Linux, macOS"}
$ python3 aimee.py search lanterns
minutes-of-the-autumn-meeting.txt: Minutes of the autumn meeting
Found: 1
```

In that week, the children walk up the hill with their lanterns, and "the field is as bright as day". The two odd lines were a requirement. Now the reason stands beside them as a comment.

> **Careful:** Odd code in an old program is a question. Find out who asked for it before you delete it.

For a large system, the same idea works in pieces. Put a border around one part, as with the PDF library, build the new part behind it, compare both, switch over, and go on. Martin Fowler calls it a *strangler fig*, after a plant that grows around a tree until it stands by itself, and reports that the plan to rewrite everything at once has failed most of the time [18].

## Publish your own code as open source

Sooner or later you have something that others could use. Before you open the repository:

1. **May you?** Code you wrote for an employer may belong to the employer. So may the code of a library whose license does not fit yours.
2. **Is it clean?** Everybody will see the whole history. A password that was deleted three years ago is still in it (chapter @versions). If you find one, change the password first.
3. **License.** Choose a known one and put its text into a file `LICENSE`. A home-made text helps nobody. MIT if you want everybody to use it, GPL or AGPL if changes should stay open.
4. **README.** What it does, how to start it, an example with output, and what it does *not* do.
5. **Version.** Tag a commit, for Go `git tag v0.1.0`. The 0 says that things may still change. Then write one line per version about what is new.

What you owe the world is less than many fear. The usual licenses promise no warranty and no support. Say in the README what people can expect: "I look at this once a month" is a fair sentence.

The other direction is the better start. If you find a fault in a library, first look whether it is known. Then send what you would like to receive: version, a minimal example, what you expected, what happened. You have all of it for tabula: a letter of one page, line 2066, and the two numbers. A repair comes as a pull request with a test that was red before. Ask first if it is more than a few lines, because the maintainers will have to live with it after you have gone. And do not send them what an AI found and you did not check. They have an evening too.

Eric Raymond compared two ways of building in 1997: the *cathedral*, on which a few work behind closed doors, and the *bazaar*, where everybody can look and join in at any time, as with Linux. One sentence from it has become famous: "Given enough eyeballs, all bugs are shallow" [19]. The word to look at is "enough". The code of most projects is read by one or two people, and a hole can then stay open for years, although everybody could have seen it.

A security hole is different: report it privately, as the file `SECURITY.md` or the project's page says, and leave time for the repair.

## Exercise: choose a library with reasons

The treasurer of the club has only Python and wants a small script that prints the text of a PDF. Choose between `pypdf`, `pdfminer.six` and `pymupdf`.

**Part A: predict (5 minutes).** For each one, guess: which license, how many further packages will come along, and will it read `letter.pdf` correctly?

**Part B: try (20 minutes).** Each gets its own `venv`, so that you can see what it brings:

```console {os="Linux, macOS"}
$ python3 -m venv a
$ a/bin/pip install pypdf
$ a/bin/pip list
$ a/bin/pip show pypdf
```

Do the same in `b` and `c`. Write a few lines for each library that print the text of a file. Their pages on PyPI show how. Try them with all four PDF files in `samples`; the password of `locked.pdf` is `lantern`.

**Part C: known holes (10 minutes).** Install `pip-audit` in a `venv` `d` and check each of the others. The number in the path is that of your Python:

```console {os="Linux, macOS"}
$ d/bin/pip install pip-audit
$ d/bin/pip-audit --path a/lib/python3.14/site-packages
```

As a counter-check, do it once for a `venv` with `PyPDF2`. Who is found in *all* of them?

**Part D: decide (10 minutes).** Write five lines: your choice, two reasons, the greatest disadvantage, and what would make you change your mind. Then the question behind it: if Aimee were to use your choice in place of go-pdfium, which files would change?

<details>
<summary>Hints for the solution</summary>

**Part B.** `choice/read.py` has a function for each. All three read the letter correctly. The rest differed on 29 December 2026:

| | License | Further packages | Size of the `venv` |
|---|---|---|---|
| `pypdf` 7.4.2 | BSD | none | 18 MB |
| `pdfminer.six` 20260107 | MIT | 4 | 42 MB |
| `pymupdf` 2.3 | AGPL 3 or a paid one | 11 | 308 MB |

None complains about `scan.pdf`; they return nothing, and your script has to notice. For `locked.pdf`, `pypdf` asks for one more package, `cryptography`.

**Part C.** In all of them, the old `pip` itself was found. `a/bin/pip install --upgrade pip` ends that. `PyPDF2` has `PYSEC-2026-1835`, repaired only in `pypdf` 3.9.0.

**Part D.** We would take `pypdf`: right text, nothing else comes along, a license without conditions that hurt. Its disadvantage is that a prepared file can keep a pure Python program busy, so the script needs a time limit. In Aimee, only `pdf/pdf.go` would change, plus `go.mod`. It would have to start a Python program, and Python would have to be on every computer that imports.

</details>

### How to check your solution

- `pip list` in `a`, `b` and `c` shows different lists, and you can name the license of each choice from its own files.
- `pip-audit` finds nothing in `a` after the update of `pip`, and finds something with `PyPDF2`.
- Counter-check for the adapter: `grep -rl klippa-app --include='*.go' .` in your `aimee` names only files in `pdf`.

## Summary

- Read foreign code with a question. Search shows what exists, and a run shows what happens.
- Choose a library with your own data, then look at its health, license and dependencies, and at what a fault in it can reach.
- Put it behind an adapter, and give it only the rights it needs.
- A version number is a promise by people. Fix the versions, update on purpose, and let the tests decide.
- A scanner knows only part of what you have on board.
- No license means no permission. Copyleft must fit your plan.
- Old code: record, tidy up, compare, and only then change.

Renske has the minutes in Aimee, and knows where the second key to the dome is. It hangs in the bakery.

### Review questions

1. A `grep` finds a function whose name fits your question exactly. Why is that not the answer yet?
2. `govulncheck` reports a hole in a module you use, "but your code doesn't appear to call" it. What do you do?
3. A library goes from 1.4.2 to 1.5.0, and your program breaks. Has somebody lied?
4. Why does a characterization test keep mistakes, too?
5. An AI has modernized an old program, and the result compiles without a warning. What do you know?

<details>
<summary>Answers</summary>

1. The function may never be called, or not with your input. A breakpoint or a line of output shows whether the program gets there.
2. No alarm, but update at the next opportunity. A change in your code could call that part tomorrow.
3. Perhaps not. You may have used something that was never promised, or the author did not see that the change breaks something. The number is a statement of intent.
4. Because somebody may rely on the present behavior. First you make sure that nothing changes by accident. Then you change what is wrong on purpose, and see exactly that in the difference.
5. That the form is right. Whether it does the same, only the comparison with a recording of the old program shows.

</details>

### New terms

framework, package manager, semantic versioning, supply chain, license, open source, copyleft, legacy system, characterization test. Short explanations are in the glossary (chapter @glossary).

### What comes next

PDFium sits behind a fence because we do not trust the files that it reads. Who else sends us something, and what do they get to see? At the moment, everybody who can log in to Aimee reads everybody's notes. Chapter @secure-programs begins with exactly this hole.

## Sources {-}

1. PyPI, PyPDF2 3.0.1, <https://pypi.org/project/PyPDF2/>
2. PyPI, data of PyPDF2 with its known vulnerabilities, PYSEC-2026-1835 (CVE-2023-36464), <https://pypi.org/pypi/PyPDF2/json>
3. Martin Fowler: "InversionOfControl", 26 June 2005, <https://martinfowler.com/bliki/InversionOfControl.html>
4. The Cargo Book, "Specifying Dependencies", <https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html>
5. Go Modules Reference, "Minimal version selection (MVS)", <https://go.dev/ref/mod#minimal-version-selection>
6. Filippo Valsorda: "How Go Mitigates Supply Chain Attacks", The Go Blog, 31 March 2022, <https://go.dev/blog/supply-chain>
7. The Cargo Book, "Build Scripts", <https://doc.rust-lang.org/cargo/reference/build-scripts.html>
8. pip documentation, "Secure installs", <https://pip.pypa.io/en/stable/topics/secure-installs/>
9. Tom Preston-Werner: "Semantic Versioning 2.0.0", <https://semver.org/>
10. OpenCVE, CVE-2026-9958, <https://app.opencve.io/cve/CVE-2026-9958>
11. Andres Freund: "backdoor in upstream xz/liblzma leading to ssh server compromise", oss-security, 29 March 2024, <https://www.openwall.com/lists/oss-security/2024/03/29/4>
12. GitHub, Choose a License, "No License", <https://choosealicense.com/no-permission/>
13. Open Source Initiative, "The Open Source Definition", <https://opensource.org/osd>
14. Richard Stallman: "Initial Announcement" of the GNU Project, 27 September 1983, <https://www.gnu.org/gnu/initial-announcement>
15. Open Source Initiative: "History of the Open Source Initiative", <https://opensource.org/about/history-of-the-open-source-initiative>
16. Michael Feathers: "Working Effectively with Legacy Code", 2004, quoted by Nicolas Carlo, "What is Legacy Code? Is it code without tests?", <https://understandlegacycode.com/blog/what-is-legacy-code-is-it-code-without-tests/>
17. Michael Feathers: "Characterization Testing", 8 August 2016, <https://michaelfeathers.silvrback.com/characterization-testing>
18. Martin Fowler: "StranglerFigApplication", 22 August 2024, <https://martinfowler.com/bliki/StranglerFigApplication.html>
19. Eric S. Raymond: "The Cathedral and the Bazaar", first version 1997, <https://catb.org/~esr/writings/cathedral-bazaar/cathedral-bazaar/index.html>

Further reading: the README of go-pdfium, sections "WebAssembly" and "Support Policy", <https://github.com/klippa-app/go-pdfium>, and the license of MuPDF, <https://github.com/ArtifexSoftware/mupdf>.

Renske, Mr. Łukasik, the club, its papers and `nights.c` are invented. The PDF files were made for this book.
