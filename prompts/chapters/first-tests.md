# Testing: tests that prove something

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can write tests that turn red at a real fault, and you can show that they do.
- **Prerequisites:** chapter @algorithms, and your folder `aimee` as chapter @styles left it, with the folder `collection` in it. Go and Rust are needed only for one comparison.
- **Why it matters:** Alone: tests are the second opinion when no other person is there. With AI: they check the result without you having to trust every line, but tests by the same AI repeat its misunderstanding.
- **Languages:** Python leads, with pytest. The same table of cases once in Go (`go test`) and once in Rust (`rustc --test`, because Cargo comes later).
- **Aimee:** before: the modules from the chapter on programming styles. After: the same modules, plus `test_text.py`, `test_ranking.py`, `test_questions.py`, `test_aimee.py`, `test_add.py` and `faults.py`. `more_tests.py` is the solution of the exercise.
- **Security Book:** `simulating-attacks`: begin with a sentence that can turn out false, and note the expected result before the test. In the section on the expectation.
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, pytest 9.0.2, Go 1.26.8, Rust 1.93.1). `code/test.py` is our own check and no example for the reader. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
A toy library charges late fees. An AI wrote the function and four green tests, and the first family that is on time has to pay. The summary returns to it.

## Outline and content
- All green, and still broken: what a test proves
  Four weak tests and the reason for each. Dijkstra: presence of bugs, not their absence.
- Your first unit test
  Install pytest, a test that is red at first because of a wrong expectation, reading the message, the rules for names.
- Write down the expectation first
  A table on paper becomes a parametrized test. Regression. Kent Beck and test-driven development in one paragraph, because the chapter on Smalltalk shows it. An AI must not change the tests.
  - The fault that comes back
- Edge cases
  Five questions, tried on `late_fee` and `split`. The same test in Go and Rust.
  - The same test in Go and Rust
- The counter-check: a test must be able to fail
  A loop over nothing, a fault in `text.py`, a table of tests that prove little.
- Unit tests and integration tests
  Why pure functions are easy to test. `rank` with three small notes, the twenty questions of the collection with three known gaps, the whole program in a temporary folder.
  - Do the parts fit together?
  - The whole program
- Test doubles and mocks
  A fixed day, stub, fake and mock. A mock stays green while notes are lost.
  - When a mock deceives
- Break it on purpose
  - Which lines were run?
    Code coverage with Python's `trace`: the AI's four tests reach every line of `late_fee` and miss day 14.
  - Which faults do they find?
    The twenty questions miss a reversed order. Mutation testing with `faults.py`.
- Exercise: how many faults do your tests find?

## Figures
- `kinds-of-tests.svg`: which modules each of three test files runs, how long its slowest test takes, and where to look when it is red. Caption: "The more a test touches, the more it can notice, and the less it says about where to look."

## Exercise
- Part A: predict (10 minutes)
- Part B: count (5 minutes)
- Part C: close the gaps (25 minutes)
- Part D: your own faults (15 minutes)

## Take care
- Three of the twenty questions cannot be answered by a search by words. They are marked with `xfail(strict=True)`, so that part III notices when they succeed.
- The questions compare sets. The order of the hits has a test of its own in `test_ranking.py`.
- `faults.py` finds 4 of 7 faults on purpose. The change from `<= 1` to `<= 2` in `similar` changes no result.
- With `(days - 13)` in Go and Rust, day 14 stays right, because the `if` returns before.
- If `ranking.py`, `notes.py` or `text.py` change, the texts in `FAULTS` must still occur exactly once.

## New terms
test (Test), assertion (Zusicherung), unit test (Unittest), integration test (Integrationstest), edge case (Grenzfall), regression (Regression), counter-check (Gegenprobe), test double (Testdoppel), mock object (Mock), code coverage (Testabdeckung), mutation testing (Mutationstest)

## Sources
- Edsger W. Dijkstra: "The Humble Programmer", ACM Turing Lecture 1972, EWD340, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD340.html>
- pytest documentation, "Get Started", <https://docs.pytest.org/en/stable/getting-started.html>
- pytest documentation, "Good Integration Practices", <https://docs.pytest.org/en/stable/explanation/goodpractices.html>
- Kent Beck: "Canon TDD", 11 December 2023, <https://newsletter.kentbeck.com/p/canon-tdd>
- Go documentation, package `testing`, <https://pkg.go.dev/testing>
- Go Wiki, "TableDrivenTests", <https://go.dev/wiki/TableDrivenTests>
- The rustc book, "Tests", <https://doc.rust-lang.org/rustc/tests/index.html>
- pytest documentation, "How to use skip and xfail to deal with tests that cannot succeed", <https://docs.pytest.org/en/stable/how-to/skipping.html>
- pytest documentation, "How to use temporary directories and files in tests", <https://docs.pytest.org/en/stable/how-to/tmp_path.html>
- pytest documentation, "How to monkeypatch/mock modules and environments", <https://docs.pytest.org/en/stable/how-to/monkeypatch.html>
- Martin Fowler: "Test Double", 17 January 2006, <https://martinfowler.com/bliki/TestDouble.html>
- Python documentation, "unittest.mock: mock object library", section "Autospeccing", <https://docs.python.org/3/library/unittest.mock.html>
- Andrew Trenk, Dillon Bly: "Test Doubles", in: Software Engineering at Google, <https://abseil.io/resources/swe-book/html/ch13.html>
- Python documentation, "trace: Trace or track Python statement execution", <https://docs.python.org/3/library/trace.html>
- Timothy A. Budd, Richard A. DeMillo, Richard J. Lipton, Frederick G. Sayward: "Theoretical and Empirical Studies on Using Program Mutation to Test the Functional Correctness of Programs", 1980, <https://apps.dtic.mil/sti/pdfs/ADA083078.pdf>
