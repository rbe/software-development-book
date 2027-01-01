# Libraries, legacy code and open source

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can find your way into a foreign project and decide about a foreign library with reasons.
- **Prerequisites:** chapters @design-patterns and @debugging. Start with your state from chapter @distributed-systems, with the repaired `lexer.go` from chapter @debugging in it. You need Go, Delve and gcc, and Python for the exercise.
- **Why it matters:** Alone: every library is a promise that you have to keep yourself. With AI: it proposes a library in seconds, often an outdated one, and does not say what comes along.
- **Languages:** Go leads, with a PDF library for Aimee. Python and Rust join for package management, Python also in the exercise. Old C is the legacy system.
- **Aimee:** before: the state of chapter @distributed-systems (without its `trials/`, except `practice.go` and `provider`) with the repaired `query/lexer.go` and `query/fuzz_test.go` of chapter @debugging. After: `aimee-import` reads PDF files. New are the package `pdf` (the adapter around go-pdfium, `Text(data) (string, error)`), `importer/pdf.go` (`PDF(data) ([]Note, error)`), and one entry, `".pdf": PDF`, in the map `formats` of @design-patterns, without `text(...)`, because a PDF is bytes. `importer.Import` stays as it is. `choice/` and `legacy/` belong to the chapter and are not carried over.
- **People:** Richard Stallman, Bruce Perens, Eric Raymond.
- **Security Book:** `vulnerabilities`: CVE names, CVSS measures severity and not risk, in the section on versions; `common-attacks`: the detour through the supplier, in the same section.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. govulncheck used a database built from the repository golang/vulndb, because `vuln.go.dev` was not reachable. AI answers from Qwen3 4B. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Renske gets the minutes of the observatory club as a PDF, and Aimee refuses them. One command would fetch a library of 45,352 lines. The minutes also hold the task and the answer for the section on legacy code: Saturdays from January on, and the lanterns in the first week of November.

## Outline and content
- Forty thousand lines you did not write: read with a question
  The library tabula glues words together. The question: how does it decide where a word ends?
  - First try it, then ask
  - From the outside to the line
    README, folders, tests, history. `grep` finds a fitting function that never runs, the debugger proves it. The line with 0.3, two measured gaps, and the fault switched off in a copy.
- Choose a library
  A real AI answer that recommends the abandoned PyPDF2.
  - Library or framework
  - Three candidates
    tabula, go-fitz (AGPL, C), go-pdfium (MIT, C++ in WebAssembly). Own files decide first.
  - Put it behind an adapter
    Branch, copy, `git diff --stat`, a table "What changed". One package knows the library. No disk, 256 MiB, one minute. A test that wants to break out, with its counter-check.
- Package managers of the three languages
  A table for pip, go and cargo. Who chooses which version, and who runs foreign code while installing.
  - What came along?
    `cargo tree`, `go version -m`, the figure.
- Versions, updates and the supply chain
  Semantic versioning and its limits.
  - Holes in other people's code
    CVE, CVSS, govulncheck, and what it cannot see: PDFium.
  - The supply chain
    xz. Fewer, fixed, on purpose, fenced.
- Licenses
  None, permissive, copyleft, network copyleft. No legal advice.
- Legacy code: change it safely
  Michael Feathers.
  - Record what it does
    A characterization test; `compare.py` of @clean-code was one.
  - Tidy up, then change
    The version of an AI turned the condition around. The odd lines about November were a requirement. Strangler fig in two sentences.
- Publish your own code as open source
  Five steps before opening, and how to report a fault to others.
- Exercise: choose a library with reasons
  See below.

## Figures
- `dependencies.svg`: what go-pdfium brings, with licenses and lines, above and below the line that Go's tools can see. Caption: "You see only the topmost library when you choose. What stands below the dashed line appears in no list of Go, and it is the part that touches the strangers' files."

## Exercise
- Part A: predict license, further packages and result for three Python libraries (5 minutes)
- Part B: try each in its own `venv` (20 minutes)
- Part C: known holes with `pip-audit`, counter-check with `PyPDF2` (10 minutes)
- Part D: decide in five lines, and name the files of Aimee that would change (10 minutes)

## Take care
- Versions, numbers of holes and sizes age. Before a release, run the comparison again. The line numbers 816 and 2066 belong to tabula 1.6.14.
- `legacy/nights_ai.c` is the unchanged answer of a model, wrong on purpose. `nights.c` needs `-std=gnu89`.
- Without `FSConfig`, go-pdfium sees the whole disk. A custom `RuntimeConfig` must name the core features again.
- go-pdfium 1.22.0 needs Go 1.26.7.
- Speak of tabula with respect: a young library by few people, and the letter is a hard case.
- `samples/*.pdf` were made for the book: `minutes.pdf` with LibreOffice, `letter.pdf` with XeLaTeX, `scan.pdf` from a picture of the minutes, `locked.pdf` with pypdf (password `lantern`). The fonts in them are Liberation.

## New terms
framework, package manager (Paketverwaltung), semantic versioning (Semantische Versionierung), supply chain (Lieferkette), license (Lizenz), open source, copyleft, legacy system (Altsystem), characterization test (Charakterisierungstest)

## Sources
- PyPI, PyPDF2 3.0.1, <https://pypi.org/project/PyPDF2/>
- PyPI, data of PyPDF2 with its known vulnerabilities, PYSEC-2026-1835 (CVE-2023-36464), <https://pypi.org/pypi/PyPDF2/json>
- Martin Fowler: "InversionOfControl", 26 June 2005, <https://martinfowler.com/bliki/InversionOfControl.html>
- The Cargo Book, "Specifying Dependencies", <https://doc.rust-lang.org/cargo/reference/specifying-dependencies.html>
- Go Modules Reference, "Minimal version selection (MVS)", <https://go.dev/ref/mod#minimal-version-selection>
- Filippo Valsorda: "How Go Mitigates Supply Chain Attacks", The Go Blog, 31 March 2022, <https://go.dev/blog/supply-chain>
- The Cargo Book, "Build Scripts", <https://doc.rust-lang.org/cargo/reference/build-scripts.html>
- pip documentation, "Secure installs", <https://pip.pypa.io/en/stable/topics/secure-installs/>
- Tom Preston-Werner: "Semantic Versioning 2.0.0", <https://semver.org/>
- OpenCVE, CVE-2026-9958, <https://app.opencve.io/cve/CVE-2026-9958>
- Andres Freund: "backdoor in upstream xz/liblzma leading to ssh server compromise", oss-security, 29 March 2024, <https://www.openwall.com/lists/oss-security/2024/03/29/4>
- GitHub, Choose a License, "No License", <https://choosealicense.com/no-permission/>
- Open Source Initiative, "The Open Source Definition", <https://opensource.org/osd>
- Richard Stallman: "Initial Announcement" of the GNU Project, 27 September 1983, <https://www.gnu.org/gnu/initial-announcement>
- Open Source Initiative: "History of the Open Source Initiative", <https://opensource.org/about/history-of-the-open-source-initiative>
- Michael Feathers: "Working Effectively with Legacy Code", 2004, quoted by Nicolas Carlo, "What is Legacy Code? Is it code without tests?", <https://understandlegacycode.com/blog/what-is-legacy-code-is-it-code-without-tests/>
- Michael Feathers: "Characterization Testing", 8 August 2016, <https://michaelfeathers.silvrback.com/characterization-testing>
- Martin Fowler: "StranglerFigApplication", 22 August 2024, <https://martinfowler.com/bliki/StranglerFigApplication.html>
- Eric S. Raymond: "The Cathedral and the Bazaar", first version 1997, <https://catb.org/~esr/writings/cathedral-bazaar/cathedral-bazaar/index.html>
