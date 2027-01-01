# Testing: tests that prove something

**Learning goal:** After this chapter you can write tests that turn red at a real fault, and you can show that they do.

**Prerequisites:** chapter @algorithms, and your folder `aimee` as chapter @styles left it, with the folder `collection` in it. Go and Rust are needed only for one comparison.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, pytest 9.0.2, Go 1.26.8 and Rust 1.93.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. In the repository of the programs, the folder of this chapter also holds `toys` and a file `test.py`, our own check of the book. Your tests do not need it. State: December 2026.

## All green, and still broken: what a test proves

Ines runs a toy library in a community center. A toy may stay with a family for 14 days. After that, each day costs 50 cents, and nobody pays more than 5 euros. Ines had an AI write the function that calculates the fee in cents, and asked for tests too:

```python {file=toys/fee_ai.py}
def late_fee(days):
    if days < 14:
        return 0
    return min((days - 13) * 50, 500)
```

There were four of them, and all four were green. On the first Saturday, a boy brings back a marble run after exactly 14 days. The program wants 50 cents. The boy has been told that he is on time, and he is right.

A **test** is a small program that runs a piece of another program and compares the result with an expected one. "Green" means that the results agree, "red" that they do not. These are the tests:

```python {file=toys/test_fee_ai.py}
def test_on_time():
    assert late_fee(3) == 0


def test_a_little_late():
    assert late_fee(16) == 150


def test_late():
    assert late_fee(20) > 0


def test_very_late():
    assert late_fee(100) == 500
```

Before you read on, look for the reason why they saw nothing.

After 16 days, a toy is two days late. That makes 100 cents. The second test demands 150, because somebody ran the function and copied its answer into the test. Such a test proves that the program does what it does. The third one is content with any fee at all. The other two are right, but they ask about days 3 and 100, and the fault sits at day 14.

So what does a green test prove? That this input gave this result, in this run. In 1972, Edsger Dijkstra, one of the people who made programming a science, said in a lecture that testing "can be a very effective way to show the presence of bugs, but is hopelessly inadequate for showing their absence" [1]. A *bug* is a fault in a program. No number of green tests changes that, for there are always more inputs than tests.

That sounds discouraging, but it tells you what a good test is: one that would have shown a fault if there were one. Such tests are a second opinion for those who have nobody to ask, and they check the code of an AI without your having to trust each line. Tests from the same AI help less than they seem to, because whoever misunderstood the rule once will misunderstand it in both files.

## Your first unit test

Python can test with what it has, but this book uses **pytest**, a program that finds tests, runs them and explains what went wrong.

**Linux:** On Ubuntu, it is a package:

```console {os=Linux}
$ sudo apt install python3-pytest
```

**macOS and Windows:** `python3 -m pip install pytest` fetches it [2].

Make a file `test_text.py` in your folder `aimee`. It tests the function `split`, which turns a text into words:

```python
from text import split


def test_split_cuts_off_punctuation():
    assert split("Ladder, shed!") == ["ladder", "shed!"]
```

There is an exclamation mark too many in the last line. Leave it there for now. Our first test should be red, so that you see what that looks like:

```console {os=all}
$ python3 -m pytest test_text.py
collected 1 item

test_text.py F                                                           [100%]

=================================== FAILURES ===================================
_______________________ test_split_cuts_off_punctuation ________________________

    def test_split_cuts_off_punctuation():
>       assert split("Ladder, shed!") == ["ladder", "shed!"]
E       AssertionError: assert ['ladder', 'shed'] == ['ladder', 'shed!']
E         
E         At index 1 diff: 'shed' != 'shed!'
E         Use -v to get more diff

test_text.py:5: AssertionError
```

The output is slightly shortened. The line with `>` is the one that failed. Below it, the left side is what the program returned, the right side what you expected, and then comes the first difference. Either of the two can be wrong. Here it is the expectation, so remove the exclamation mark:

```console {os=all}
$ python3 -m pytest test_text.py
collected 1 item

test_text.py .                                                           [100%]

============================== 1 passed in 0.01s ===============================
```

The rules of the game are few:

- pytest looks into files whose names begin with `test_`, and runs the functions whose names begin with `test` [3].
- `assert` is followed by a condition. If it is false, the test stops there and is red. Such a statement about what must be true at this point is called an **assertion**.
- The name of the test says what should hold. When it turns red, the name is the first thing you read.

A test like this one, which checks a single small piece by itself, is a **unit test**. The unit is usually one function.

`python3 -m pytest` without a file name runs all tests in the folder and below it. That should become a habit after every change, like looking in both directions before crossing a street.

## Write down the expectation first

Where does the expected value come from? If it comes from the program, you have built the second test of Ines's AI. It has to come from somewhere else: from the rule, from a calculation on paper, from a collection of known answers. The easiest way to be sure is to write it down before you see any output.

You know this habit. *Predict, then run* is the same thing, and a test is a prediction that is kept. The people who test the security of networks begin in the same way: with one sentence that can turn out false, and with the expected result noted before the test. The chapter ["Simulating Attacks in the Lab"](https://github.com/rbe/security-book/blob/main/chapters/simulating-attacks/content/simulating-attacks.md) of the Security Book shows this with a firewall.

"The fee should be right" cannot be false. "After 14 days, the fee is 0" can. So go through the rule of the toy library with a pencil:

| Days | Why this one | Fee in cents |
|---|---|---|
| 0 | brought back at once | 0 |
| 14 | the last free day | 0 |
| 15 | the first late day | 50 |
| 23 | nine days late, just below the limit | 450 |
| 24 | ten days late, exactly at the limit | 500 |
| 25 | the limit holds | 500 |

Make a folder `toys` beside `aimee`, and copy the function of the AI from above into a file `fee.py` there. The table becomes a test almost word for word. `test_fee.py`:

```python {file=toys/test_fee.py}
import pytest

from fee import late_fee


@pytest.mark.parametrize("days, expected", [
    (0, 0),
    (14, 0),
    (15, 50),
    (23, 450),
    (24, 500),
    (25, 500),
])
def test_late_fee(days, expected):
    assert late_fee(days) == expected
```

The line with the `@` stands above a function and gives it something extra. Here it tells pytest to run the test once for each pair in the list, with the two values as `days` and `expected`. How many of the six will be red?

```console {os=all}
$ python3 -m pytest -q test_fee.py
FAILED test_fee.py::test_late_fee[14-0] - assert 50 == 0
FAILED test_fee.py::test_late_fee[15-50] - assert 100 == 50
FAILED test_fee.py::test_late_fee[23-450] - assert 500 == 450
3 failed, 3 passed in 0.02s
```

`-q` stands for quiet, and we show only the end. It is one fault, and it shows in three places. In the square brackets stand the values of each case. Now correct the function so that it says what the rule says:

```python {file=toys/fee.py}
def late_fee(days):
    if days <= 14:
        return 0
    return min((days - 14) * 50, 500)
```

All six are green. This is worth more than six green tests written afterwards, because you have seen them red for the right reason.

### The fault that comes back

Keep the test. When something that used to work stops working after a change, that is called a **regression**. It happens easily: somebody tidies up the function next year, takes day 14 for the first late one, and the boy with the marble run is back at the counter. The test needs a hundredth of a second to say so.

From this follows a simple rule for every fault you find: first write a test that shows it, then repair it. Then you know that you have found the fault and not its neighbor, and that it cannot return unnoticed.

Some people go further and write *every* piece of code this way: one small test that is red, just enough code to make it green, then tidy up. Kent Beck, who made it known and wrote down its steps, calls it *test-driven development* [4]. It gets a stage of its own in part II, in chapter @smalltalk.

With an AI, the order helps in a very practical way. Write the table yourself, hand it over as a test, and let the AI write the function. Say that it must not change the tests, and check afterwards that it did not. A red test can be made green in two ways, and one of them is an eraser.

## Edge cases

Faults do not spread evenly. They gather where something begins, ends or is missing. An input at such a place is an **edge case**. Day 14 is one, and so is the empty text.

This list of questions finds most of them:

| Ask | For `late_fee` | For `split` |
|---|---|---|
| What if there is nothing? | 0 days | `""` |
| What lies exactly at the border, and beside it? | 14 and 15, 23 to 25 | punctuation at the end of a word |
| What if nothing is left over? | | `"... !"` |
| What is allowed, but unusual? | 100 days | `don't`, `ß`, an accent stored separately |
| What should never come? | -1 days | |

The last row needs a decision and not a test: may there be -1 days? For the function, it is a toy on time. If the date was mistyped, somebody should say so, but that is the job of the code that reads the date.

The third column goes into `test_text.py`. Put `import pytest` and an empty line at the top, and this at the end:

```python {file=test_text.py}
@pytest.mark.parametrize("text, expected", [
    ("", []),
    ("... !", []),
    ("don't", ["don't"]),
    ("Straße STRASSE", ["strasse", "strasse"]),
    ("caf\u00e9 cafe\u0301", ["caf\u00e9", "caf\u00e9"]),
])
def test_split_at_the_edges(text, expected):
    assert split(text) == expected
```

`\u00e9` is the finished `é`, and `\u0301` is the accent alone, which is put on the letter before it. Written in this way, you can see the difference. As plain letters, both would look the same in your editor.

```console {os=all}
$ python3 -m pytest -q test_text.py
......                                                                   [100%]
6 passed in 0.01s
```

### The same test in Go and Rust

Both languages bring their test tool along. In Go, a test lives in a file ending in `_test.go`, and its name begins with `Test` [5]. This one is `fee_test.go`, and `fee.go` holds the function `lateFee`:

```go {file=toys/fee_test.go}
func TestLateFee(t *testing.T) {
	cases := []struct{ days, expected int }{
		{0, 0}, {14, 0}, {15, 50}, {23, 450}, {24, 500}, {25, 500},
	}
	for _, c := range cases {
		if got := lateFee(c.days); got != c.expected {
			t.Errorf("lateFee(%d) = %d, expected %d", c.days, got, c.expected)
		}
	}
}
```

Go has no `assert`. You compare with `if`, and `t.Errorf` reports a difference and goes on with the next case. In the Go community, a list of cases with a loop is so common that it has a name, *table-driven test* [6].

In Rust, a small test may stand in the same file as the function, marked with `#[test]` [7]:

```rust {file=toys/fee.rs}
#[test]
fn late_fee_at_the_borders() {
    let cases = [(0, 0), (14, 0), (15, 50), (23, 450), (24, 500), (25, 500)];
    for (days, expected) in cases {
        assert_eq!(late_fee(days), expected, "after {days} days");
    }
}
```

Copy `fee.go`, `fee_test.go` and `fee.rs` from the folder `first-tests/toys` of the repository [software-development-examples](https://github.com/rbe/software-development-examples), and run them. `rustc --test` builds a program that runs the tests:

```console {os="Linux, macOS"}
$ go test fee.go fee_test.go
ok  	command-line-arguments	0.002s
$ rustc --edition 2024 --test fee.rs
$ ./fee
running 1 test
test late_fee_at_the_borders ... ok
```

**Windows:** The last command is `.\fee.exe`.

Now put the fault in: write 13 instead of 14 in the calculation, `(days-13)`, in both files. Go lists every case that fails:

```console {os=all}
$ go test fee.go fee_test.go
--- FAIL: TestLateFee (0.00s)
    fee_test.go:11: lateFee(15) = 100, expected 50
    fee_test.go:11: lateFee(23) = 500, expected 450
```

Rust stops at the first one, `after 15 days`, with 100 on the left and 50 on the right. Why does no one complain about day 14? The `if` above it is still right, so the calculation is never reached.

## The counter-check: a test must be able to fail

Here is a test for the search. It says that every hit contains the word that was searched for. `NOTES` are three small notes, two of them with the word "cellar", and `INDEX` is their index. Read it slowly, and say whether it is any good:

```python
def test_hits_contain_the_word():
    hits = rank(NOTES, INDEX, ["celler"])
    for hit in hits:
        assert "cellar" in NOTES[hit.source]
```

It is green. It will stay green whatever you do to `rank`, because the word in the second line is misspelled. There are no hits, so the loop runs zero times, and nothing is ever compared. A line `assert len(hits) == 2` before the loop turns it red at once.

You cannot see this from the outside. A test that checks nothing and a test that finds nothing print the same dot. The only way to tell them apart is the **counter-check**: cause the fault that the test should find, and watch it turn red.

Do it with `test_text.py`. In `text.py`, delete `.casefold()` in the function `normalize`. Which of the six tests will notice?

```console {os=all}
$ python3 -m pytest -q test_text.py
FAILED test_text.py::test_split_cuts_off_punctuation - AssertionError: assert...
FAILED test_text.py::test_split_at_the_edges[Stra\xdfe STRASSE-expected3] - A...
2 failed, 4 passed in 0.02s
```

The other four have no capital letters, so they are right to stay green. Put `.casefold()` back, run the tests again, and see six dots. That last step belongs to it. A fault put in on purpose and then forgotten is an ordinary fault.

These tests look like work and prove little:

| Test | Why it stays green |
|---|---|
| runs the function, has no `assert` | notices only a crash |
| `assert hits` | content with any list that is not empty |
| the expected value was copied from the output | repeats the fault |
| an `assert` in a loop | the loop may run zero times |
| `try` around it, and `except` with `pass` | swallows the red |

> **Remember:** A test that you have never seen red has not proved anything yet.

## Unit tests and integration tests

`split` is a gift for a tester. Text goes in, a list comes out, and nothing else happens. That is a pure function, as you know from chapter @styles. Compare it with `add_note` in `aimee.py`:

| | `split(text)` | `add_note(folder, text)` |
|---|---|---|
| You must prepare | nothing | a folder |
| The result depends on | the text | the text, the folder, today's date |
| You must look at | the return value | the return value and the disk |
| Second run | the same result | another file name |

So it pays to put as much as possible into pure functions and to keep the rest thin. The function `correct` is an example. It once printed its messages. Since it returns them, one line is enough to check them.

For the search, make `test_ranking.py` with three notes that are small enough to rank in your head:

```python {file=test_ranking.py}
NOTES = {
    "a.txt": "Oven\n\nThe oven needs ten minutes more.",
    "b.txt": "Chairs\n\nThe blue chairs are in the cellar.",
    "c.txt": "Cellar\n\nThe cellar light is broken. The cellar key hangs outside.",
}
INDEX = build(NOTES)


def names(words):
    return [hit.source for hit in rank(NOTES, INDEX, words)]


def test_best_hit_comes_first():
    assert names(["cellar"]) == ["c.txt", "b.txt"]


def test_a_hit_has_all_words():
    assert names(["blue", "cellar"]) == ["b.txt"]
```

Above it belong the imports, `from index import build` and `from ranking import correct, rank`. In the order test, `c.txt` has to win against the alphabet. If the expected order were that of the names, a search that forgot to sort by score would pass too.

Then come the edges, and the message:

```python {file=test_ranking.py}
def test_nothing_to_find():
    assert names([]) == []
    assert names(["elephant"]) == []


def test_one_wrong_letter_is_corrected():
    words, messages = correct(INDEX, ["celar"])
    assert words == ["cellar"]
    assert messages == ['No note has "celar". Searching for "cellar".']
```

### Do the parts fit together?

Each part can be right by itself while the whole is wrong, as when one module writes words in small letters and another one looks for capitals. A test that lets several parts work together is an **integration test**. The border to the unit test is not sharp, since `rank` also calls `split`. The question is what you want to find out.

For Aimee, the collection was made for this. `questions.tsv` holds twenty questions, the words to search for, and the names of the right notes. Somebody wrote those down by reading the notes, not by asking Aimee. The new file is `test_questions.py`:

```python {file=test_questions.py}
COLLECTION = Path(__file__).parent / "collection"
NOTES, PROBLEMS = read_folder(COLLECTION)
INDEX = build(NOTES)

# A search by words cannot answer these. They need the meaning.
NOT_YET = ["terrace river", "café terrace", "emil telescope"]
```

`__file__` is the path of the test file itself, so the collection is found from whatever folder you start pytest. The imports are `Path`, `pytest`, `build`, `read_folder`, `rank` and `split`. The next function turns the lines of the file into cases:

```python {file=test_questions.py}
def questions():
    lines = (COLLECTION / "questions.tsv").read_text(encoding="utf-8").splitlines()
    cases = []
    for line in lines[1:]:
        _, words, names = line.split("\t")
        marks = []
        if words in NOT_YET:
            marks = [pytest.mark.xfail(strict=True)]
        cases.append(pytest.param(words, set(names.split()), marks=marks, id=words))
    return cases
```

`pytest.param` is one case with extras: a mark, and a name (`id`) that appears when the case turns red. And these are the tests:

```python {file=test_questions.py}
def test_the_collection_is_complete():
    assert len(NOTES) == 40
    assert PROBLEMS == []
    assert len(questions()) == 20


@pytest.mark.parametrize("words, expected", questions())
def test_question(words, expected):
    hits = rank(NOTES, INDEX, split(words))
    assert {hit.source for hit in hits} == expected
```

The last line collects the names of the hits in a set and compares it with the expected one. The first test guards against the loop over nothing: with an empty collection, there would be no questions and no red.

Three questions fail, and they should be allowed to. The beer garden lies by the river, but its note never says "terrace". The café in Lyon has a *terrasse*, in French. No search by words can know this. You could delete the three questions, and then nobody would remember the gap. `xfail` marks them as expected failures, and `strict=True` adds: if one of them ever succeeds, the test run is red [8]. In part III, when Aimee searches by meaning, these three will report for duty.

```console {os=all}
$ python3 -m pytest -q test_questions.py
....x.x...x..........                                                    [100%]
18 passed, 3 xfailed in 0.03s
```

### The whole program

The widest test starts Aimee as a person would. This is `test_aimee.py`:

```python {file=test_aimee.py}
PROGRAM = Path(__file__).parent / "aimee.py"


def aimee(folder, *words):
    command = [sys.executable, str(PROGRAM), "--notes", str(folder), *words]
    return subprocess.run(command, capture_output=True, encoding="utf-8")


def test_add_then_search(tmp_path):
    added = aimee(tmp_path, "add", "2026-05-14 The ladder is in the shed.")
    assert added.returncode == 0

    found = aimee(tmp_path, "search", "LADDER")
    assert "The ladder is in the shed." in found.stdout
    assert "Found: 1" in found.stdout
```

`subprocess.run` starts another program and collects its output and its exit code. `sys.executable` is the Python that is running already. The imports are `subprocess`, `sys` and `Path`.

The error message for a missing folder deserves a test as well:

```python {file=test_aimee.py}
def test_missing_folder(tmp_path):
    result = aimee(tmp_path / "nowhere", "list")
    assert result.returncode == 1
    assert "I cannot find the folder" in result.stderr
```

A parameter called `tmp_path` is a request to pytest: give this test an empty folder of its own [9]. Such a helper that pytest hands to a test is called a *fixture*. Your real notes are never touched, and no test sees what another one left behind.

![A grid with three columns. The unit test runs only text.py. The integration test runs text.py, notes.py, index.py and ranking.py and reads files. The test of the whole program runs everything, aimee.py included, and is the slowest with 100 milliseconds.](../images/kinds-of-tests.svg)
*Figure: The more a test touches, the more it can notice, and the less it says about where to look.*

You need all three kinds, but in different numbers. Many small tests cover the edges, because each costs next to nothing and points to the place. A few wide ones prove that the parts are connected.

## Test doubles and mocks

`add_note` puts today's date into the file name if the note has none. What do you expect in the test? Whatever you write is wrong tomorrow.

The way out is a stand-in. A **test double** takes the place of a real part during a test, like a stunt double in a film. Here it replaces the calendar. The file is `test_add.py`, and it begins with the imports `date` from `datetime`, `Mock` from `unittest.mock`, and `aimee`:

```python {file=test_add.py}
class FixedDay(date):
    @classmethod
    def today(cls):
        return date(2026, 5, 14)


def test_add_puts_today_into_the_name(tmp_path, monkeypatch):
    monkeypatch.setattr(aimee, "date", FixedDay)
    name = aimee.add_note(tmp_path, "Water the lemon tree")
    assert name == "2026-05-14-water-the-lemon-tree.txt"
```

`FixedDay` can do everything that `date` can, but its `today` is always the same (`@classmethod` belongs to a method that is called on the class itself). `monkeypatch` is a fixture that swaps something in a module and puts the original back after the test [10].

The doubles have names, collected by Gerard Meszaros [11]. The three you will meet most often:

| Double | What it does | Example |
|---|---|---|
| stub | gives fixed answers | `FixedDay` |
| fake | really works, but takes a shortcut | a store for notes in memory instead of on disk |
| mock | knows which calls to expect, and checks them | `Mock` in the next test |

### When a mock deceives

A **mock object** answers another question than the tests so far. They ask what came out. A mock asks whether it was called. Python has one ready:

```python {file=test_add.py}
def test_add_calls_save(tmp_path, monkeypatch):
    save = Mock()
    monkeypatch.setattr(aimee, "save", save)
    aimee.add_note(tmp_path, "2026-05-14 Water the lemon tree")
    save.assert_called_once()


def test_add_writes_the_note(tmp_path):
    name = aimee.add_note(tmp_path, "2026-05-14 Water the lemon tree")
    text = (tmp_path / name).read_text(encoding="utf-8")
    assert text == "2026-05-14 Water the lemon tree\n"
```

The first test replaces `save` and demands that it was called exactly once. The second one replaces nothing and looks at the file.

Both are green. Now break the real `save`. In `notes.py`, replace the line `os.replace(temporary, path)` with `pass`. The new file is written, never put in its place, and then cleaned away. Predict what the two tests say:

```console {os=all}
$ python3 -m pytest -q test_add.py
FAILED test_add.py::test_add_writes_the_note - FileNotFoundError: [Errno 2] N...
1 failed, 2 passed in 0.05s
```

The mock is satisfied. `save` was called, and the note is gone. If the mock were the only test, everything would be green while Aimee prints "Noted in" and throws your notes away. Repair `notes.py` before you go on.

The reason is simple: a mock behaves the way *you* think the real part behaves. If you are wrong, or if the real part changes later, the test does not learn of it. Python's manual warns of this too, and offers `create_autospec`, which at least refuses calls that the original would not accept [12]. It would not have helped here, because the call was right.

A team of authors from Google reports the same from a large scale: tests full of mocks were easy to write, took constant work to maintain and rarely found faults. Their advice is to take the real part where possible [13].

So use a double for what you cannot have in a test: the date, chance, a service that costs money, an e-mail that would really be sent. Leave your own functions and a temporary folder real. And wherever a double stands, let at least one other test use the original.

> **Careful:** A test full of mocks turns green without any preparation, which makes it tempting for people and for an AI. Count what is still real. If the answer is "nothing", the test checks the mock.

## Break it on purpose

Now run everything:

```console {os=all}
$ python3 -m pytest
collected 36 items

test_add.py ...                                                          [  8%]
test_aimee.py ..                                                         [ 13%]
test_questions.py ....x.x...x..........                                  [ 72%]
test_ranking.py ....                                                     [ 83%]
test_text.py ......                                                      [100%]

======================== 33 passed, 3 xfailed in 0.24s =========================
```

It looks good, and after this chapter that should make you suspicious. How good are these tests? Their number says little.

### Which lines were run?

You could count which lines the tests reach. Python can do it with its module `trace` [14]. Take `fee_ai.py` and `test_fee_ai.py` from the folder `first-tests/toys` of the repository, and let it watch the four tests that the AI wrote:

```console {os=all}
$ python3 -m trace --count --missing --coverdir cover --module pytest -q test_fee_ai.py
....                                                                     [100%]
4 passed in 0.13s
```

The new folder `cover` now has a listing of every file that took part, those of pytest included. `cover/fee_ai.cover` is the one we want. The number in front says how often a line was run:

```text
    1: def late_fee(days):
    4:     if days < 14:
    1:         return 0
    3:     return min((days - 13) * 50, 500)
```

The share of the lines that the tests run is called **code coverage**. Here it is all of them, 100 percent, and the boy with the marble run still pays 50 cents. Without `test_on_time`, `>>>>>>` would stand in front of `return 0`. Such a gap is useful to know: nothing at all was tested there. A full number tells you less. It says what was run, not what was checked, and the four tests would reach the same 100 percent if they only called the function and compared nothing. So use it to find what you forgot, and never as a goal, least of all for an AI, which reaches any percentage you ask for.

### Which faults do they find?

A better question is how many faults the tests find, and you can only count that if you know the faults. So put some in.

Start with one. In `ranking.py`, the function `best_first` returns `(-hit.score, hit.source)`. Remove the minus, and the worst hit comes first. Run only the twenty questions:

```console {os=all}
$ python3 -m pytest -q test_questions.py
....x.x...x..........                                                    [100%]
18 passed, 3 xfailed in 0.03s
```

They see nothing. They compare sets, and a set has no order. The whole collection with its known answers misses a fault that every user would notice. The small test with the cellar catches it. Put the minus back.

This procedure is called **mutation testing**: change the program in one small place, run the tests, and see whether they notice. The idea was worked out in the 1970s, and a report from 1980 describes it in detail [15]. A changed program that no test notices has *survived*, and it points to a gap.

By hand, this gets boring after the third fault, and boring work is what programs are for. `faults.py` has a list. Each entry names a file, a text in it, and what to put in its place:

```python {file=faults.py}
FAULTS = [
    ("text.py", ".casefold()", ""),
    ("index.py", "names & index", "names | index"),
    ("ranking.py", "-hit.score", "hit.score"),
    ("ranking.py", "<= 1]", "<= 2]"),
    ("notes.py", "os.replace(temporary, path)", "pass"),
    ("notes.py", "while path.exists():", "while False:"),
    ("aimee.py", 'if note == "":', "if False:"),
]
```

For each entry, it copies the folder, puts the fault into the copy, and runs pytest there. Your own files stay as they are. The rest of the program only counts and prints:

```python {file=faults.py}
def tests_are_green(file, old, new):
    with TemporaryDirectory() as temporary:
        copy = Path(temporary) / "aimee"
        copytree(HERE, copy)
        source = (copy / file).read_text(encoding="utf-8")
        if source.count(old) != 1:
            sys.exit(f"{file} must contain this exactly once: {old}")
        (copy / file).write_text(source.replace(old, new), encoding="utf-8")
        command = [sys.executable, "-m", "pytest", "-q"]
        result = subprocess.run(command, cwd=copy, capture_output=True)
        return result.returncode == 0
```

The exit code of pytest is 0 only if all tests ran as they should. The program has its own counter-check: it begins with a change that changes nothing, and stops if the tests are not green then. Otherwise, a computer without pytest would report that every fault was found.

## Exercise: how many faults do your tests find?

Copy `faults.py` from the repository into your folder `aimee`. All 36 tests must be green before you begin.

### Part A: predict (10 minutes)

Look up each of the seven places in the code. For each, write down what a user would notice, and whether one of your tests will find it.

### Part B: count (5 minutes)

```console {os=all}
$ python3 faults.py
```

Compare with your list. Which ones survived?

### Part C: close the gaps (25 minutes)

Write tests for the survivors in a new file `test_more.py`, the expectation first. One survivor will resist. Find out why, and do not spend more than ten minutes on it.

### Part D: your own faults (15 minutes)

Add three faults to `FAULTS`, small ones such as a tired person makes: a `<` in place of `<=`, a forgotten `not`, a 1 in place of a 0. Predict, run, count. If you have an AI at hand, let it suggest three more. It is good at faults.

<details>
<summary>Hints for the solution</summary>

**Part B.** Four of seven are found:

```console {os=all}
$ python3 faults.py
found    text.py: .casefold() -> 
found    index.py: names & index -> names | index
found    ranking.py: -hit.score -> hit.score
SURVIVED ranking.py: <= 1] -> <= 2]
found    notes.py: os.replace(temporary, path) -> pass
SURVIVED notes.py: while path.exists(): -> while False:
SURVIVED aimee.py: if note == "": -> if False:
4 of 7 faults found
```

**Part C.** The second survivor is the worst one. Two notes with the same title get the same file name, and the second one silently replaces the first:

```python {file=more_tests.py}
def test_two_notes_with_the_same_title(tmp_path):
    first = aimee.add_note(tmp_path, "2026-05-14 Water the lemon tree")
    second = aimee.add_note(tmp_path, "2026-05-14 Water the lemon tree")
    assert first != second
    assert len(list(tmp_path.iterdir())) == 2
```

The third lets an empty note through. `sys.exit` raises the exception `SystemExit`, and `pytest.raises` demands that it comes:

```python {file=more_tests.py}
def test_an_empty_note_is_refused(tmp_path):
    with pytest.raises(SystemExit):
        aimee.add_note(tmp_path, "   ")
    assert list(tmp_path.iterdir()) == []
```

The one that resists is `<= 2`. It lets words through whose lengths differ by two, but `distance` rejects them right afterwards. The result is always the same, and only the work grows. No test of the result can find it, because there is no wrong result. In mutation testing this is called an *equivalent* change.

The two tests are in the repository as `more_tests.py`. If you use that file, save it as `test_more.py`, or pytest will not find it.

</details>

### How to check your solution

- `python3 -m pytest` shows no red, with your new tests included.
- `python3 faults.py` now reports 6 of the first 7 faults, and you can explain the seventh.
- Counter-check: take `test_more.py` out of the folder and run `faults.py` again. The two survivors must return. If they do not, something else found them, and your tests were not needed.

## Summary

- A green test proves that one input gave one result. A useful test is one that would turn red at a real fault.
- The expected value comes from the rule or from paper, never from the program, and you write it down first.
- Look for faults at the edges: nothing, the border, one beside it, the unusual.
- The counter-check shows that a test can fail. Every fault you find gets a test before you repair it, so that it cannot come back as a regression.
- Unit tests are fast and point to the place. Integration tests show whether the parts fit together. Pure functions need the least preparation.
- A mock knows only what you believe about the real part. Use doubles for what you cannot have in a test.
- Code coverage says which lines the tests ran, not what they checked. Faults put in on purpose measure your tests better.

Ines gave the boy his 50 cents back, and the table with its six rows now hangs on the wall behind the counter. The AI's four tests are still in the folder, as a warning. They are still green.

### Review questions

1. All 200 tests of a program are green. What do you know about it?
2. Why was `assert late_fee(16) == 150` worse than no test?
3. Which inputs would you test for a function that gives a discount from 10 pieces on?
4. A test has a loop with an `assert` in it. What do you add, and why?
5. Your tests replace the function that sends e-mails by a mock. They are green, and no e-mail arrives. How can that be?
6. The twenty questions stayed green when the order of the hits was turned around. What does that say about them?
7. An AI reports 100 percent code coverage for its tests. What do you know, and what do you do next?

<details>
<summary>Answers</summary>

1. That 200 inputs gave the expected results, if the tests really check something. About all other inputs you know nothing.
2. It declares a wrong result to be right. Whoever repairs the function gets a red test and may believe that the repair was the mistake.
3. 9, 10 and 11, then 0 or 1, and a large number. Also decide what should happen with a negative one.
4. A check that there is something to loop over, such as the expected number of hits. Otherwise the test is green when the list is empty.
5. The mock only records that it was called. Whether the real function works, or still has the same parameters, has to be checked by another test with the original.
6. That they check which notes are found and not in which order. They are good for that, and the order needs a test of its own.
7. That every line was run at least once. Whether anything was compared, you see by reading the tests, and best by putting in a fault.

</details>

### New terms

test, assertion, unit test, integration test, edge case, regression, counter-check, test double, mock object, code coverage, mutation testing. Short explanations are in the glossary (chapter @glossary).

### What comes next

Several times in this chapter, you broke a file and had to remember how to put it back. If you forgot the minus in `ranking.py`, your tests will tell you that something is wrong, but not what the file looked like an hour ago. Chapter @versions gives your folder a memory of its own, in which every state that was once green can be found again.

## Sources {-}

1. Edsger W. Dijkstra: "The Humble Programmer", ACM Turing Lecture 1972, EWD340, <https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD340.html>
2. pytest documentation, "Get Started", <https://docs.pytest.org/en/stable/getting-started.html>
3. pytest documentation, "Good Integration Practices", <https://docs.pytest.org/en/stable/explanation/goodpractices.html>
4. Kent Beck: "Canon TDD", 11 December 2023, <https://newsletter.kentbeck.com/p/canon-tdd>
5. Go documentation, package `testing`, <https://pkg.go.dev/testing>
6. Go Wiki, "TableDrivenTests", <https://go.dev/wiki/TableDrivenTests>
7. The rustc book, "Tests", <https://doc.rust-lang.org/rustc/tests/index.html>
8. pytest documentation, "How to use skip and xfail to deal with tests that cannot succeed", <https://docs.pytest.org/en/stable/how-to/skipping.html>
9. pytest documentation, "How to use temporary directories and files in tests", <https://docs.pytest.org/en/stable/how-to/tmp_path.html>
10. pytest documentation, "How to monkeypatch/mock modules and environments", <https://docs.pytest.org/en/stable/how-to/monkeypatch.html>
11. Martin Fowler: "Test Double", 17 January 2006, <https://martinfowler.com/bliki/TestDouble.html>
12. Python documentation, "unittest.mock: mock object library", section "Autospeccing", <https://docs.python.org/3/library/unittest.mock.html>
13. Andrew Trenk, Dillon Bly: "Test Doubles", in: Software Engineering at Google, <https://abseil.io/resources/swe-book/html/ch13.html>
14. Python documentation, "trace: Trace or track Python statement execution", <https://docs.python.org/3/library/trace.html>
15. Timothy A. Budd, Richard A. DeMillo, Richard J. Lipton, Frederick G. Sayward: "Theoretical and Empirical Studies on Using Program Mutation to Test the Functional Correctness of Programs", 1980, <https://apps.dtic.mil/sti/pdfs/ADA083078.pdf>

Ines, the toy library, the boy with the marble run, the program of the AI with its tests, and all notes are invented.
