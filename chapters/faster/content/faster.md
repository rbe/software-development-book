# Performance: faster, but measured

**Learning goal:** After this chapter you can find the slowest place in a program by measuring, improve it and prove the gain.

**Prerequisites:** chapters @memory, @algorithms and @source-to-machine, and your folder `aimee` as chapter @source-to-machine left it, with `collection` in it. You need Go, Rust with Cargo, make and pytest, and a connection to the internet for the first build.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Rust and Cargo 1.93.1, Go 1.26.8, gcc 15.2.0, pytest 9.0.2 and GNU Make 4.4.1. The machine is a rented virtual one with four Intel Xeon processors at 2.1 GHz, and other programs were running on it, so its times vary. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## The wrong suspect: why guessing fails

The electricity bill has doubled. The suspect is found at breakfast: the new television, large and always on. For a week everybody sits in front of a dark screen and feels thrifty. Then somebody borrows a power meter, a small box that goes between plug and socket. The television is innocent. It is the old freezer in the cellar, which has been running day and night to keep three bags of peas cold.

Programs are like that household. Milan looks after the logbooks of a sailing club and has put 2,000 reports into Aimee. A search now takes longer than Milan likes, and Milan knows why: "2,000 files! Of course it's the disk." The next step would be a weekend spent on a clever way of reading files.

Let us rebuild that folder. Start with your state from chapter @source-to-machine, with everything committed. Copy `big.py` and `bench.py` from the folder `faster` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). `big.py` mixes the words of the collection into as many reports as you like:

```console {os="Linux, macOS"}
$ make
$ python3 big.py big 2000
$ python3 aimee.py --notes big search ladder
...
Found: 638
```

Now guess before you go on. A search reads the files, splits them into words, builds the index, asks the Go program which notes match, and sorts the hits. Write down which step takes the most time, and what share of the whole. Keep the paper.

You are in good company if you are wrong. In 1974, Donald Knuth wrote about programmers who had begun to use measuring tools, and what they all found out: "their intuitive guesses fail" [1]. On the same page stands the famous sentence that "premature optimization is the root of all evil" [1]. It is often quoted as an excuse to ignore speed. Knuth went on to say that a small part of a program is worth the effort, about three percent, and that you should work on it once you have found it.

Nobody will tell Milan that this weekend goes into the television. Only a measurement does. The same holds for "a faster version" of some function that an AI writes in half a minute. It may really be faster. It may also be the wrong function, or give other results.

## Measuring running time and its spread

How long does a search take? Run one, look at the clock, and you have a number. Run it again, and you have another one. Three of our runs of the same search took 613, 569 and 682 milliseconds. Which one is right?

All of them. While your program runs, the system also fetches mail, draws a window, and moves work from one processor to another. So a running time is a range. A **benchmark** is a measurement that is repeated under the same conditions, in order to compare. This is the core of `bench.py`:

```python {file=bench.py}
def compare(candidates: dict[str, Callable[[], object]], rounds: int = 21) -> None:
    times: dict[str, list[float]] = {name: [] for name in candidates}
    for _ in range(rounds):
        for name, function in candidates.items():
            start = perf_counter()
            function()
            times[name].append((perf_counter() - start) * 1000)
    print(" fastest   middle  slowest  (milliseconds)")
    for name, values in times.items():
        values.sort()
        print(f"{values[0]:8.1f} {values[rounds // 2]:8.1f} {values[-1]:8.1f}  {name}")
```

`milliseconds` from chapter @data-structures gave you the middle one of five runs. This function adds two things. It shows the fastest and the slowest run as well, so that you see how much a number can be trusted. And it takes the candidates in turn: A, B, A, B. If the computer gets busy for ten seconds, both suffer.

The rest of the file lets you pass whole commands. Before you compare two programs, compare one with itself. What should come out?

```console {os="Linux, macOS"}
$ python3 bench.py "python3 aimee.py --notes big search ladder" "python3 aimee.py --notes big search ladder"
 fastest   middle  slowest  (milliseconds)
   569.4    612.9    682.3  1 python3 aimee.py --notes big search ladder
   573.8    603.2    786.4  2 python3 aimee.py --notes big search ladder
```

This twin is the counter-check of every benchmark. The two lines ought to be equal, and they differ by one or two percent. So on this machine a gain of two percent means nothing. If your twins differ by a fifth, close the browser and repeat.

Which of the three columns should you read? Other programs can only make yours slower, never faster. That is why the manual of Python's own tool `timeit` recommends the lowest value [2]. The middle one tells you what a user will usually see. Look at both. If they tell different stories, you have not measured enough.

Three mistakes make a benchmark worthless:

| Mistake | What happens | Remedy |
|---|---|---|
| The faster version gives another result | You praise a bug | Compare the results first |
| The compiler sees that nobody uses the result | It removes the work, and you measure nothing | `black_box` in Rust, `b.Loop()` in Go |
| Built without optimization | You measure a build that nobody uses | `cargo build --release`, `rustc -O` |

> **Remember:** A single time is an anecdote. Compare many runs, taken in turn, and check with a twin how large a difference must be before it counts.

Milan's machine has now told us *that* a search takes about 0.6 seconds. We still do not know where.

## Reading a profile

A **profiler** shows in which functions a program spends its time. It is the power meter, one for every socket in the house. Python brings one along, called `cProfile`. `-s tottime` sorts by the time in the function itself:

```console {os=all}
$ python3 -m cProfile -s tottime aimee.py --notes big search ladder
...
         5714712 function calls (5714395 primitive calls) in 1.896 seconds

   Ordered by: internal time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
   796677    0.619    0.000    0.958    0.000 text.py:9(trim)
     2639    0.280    0.000    1.389    0.001 text.py:21(split)
  1722025    0.196    0.000    0.196    0.000 {built-in method unicodedata.category}
      532    0.153    0.000    0.153    0.000 {method 'poll' of 'select.poll' objects}
1600569    0.144    0.000    0.144    0.000 {built-in method builtins.len}
        1    0.122    0.122    1.279    1.279 index.py:5(build)
```

(We shortened one long number.) Three columns matter:

| Column | What it says |
|---|---|
| `ncalls` | how often the function was called |
| `tottime` | time in the function itself |
| `cumtime` | time in the function and everything it called |

At the top is `trim`, the helper that cuts punctuation off a word. `split` is called 2,639 times: 2,000 times for the index, 638 times more because the ranking splits each hit again, and once for the query. With everything it calls, it takes 1.39 of 1.9 seconds. `poll` is Aimee waiting for the Go program. And the disk? You have to look much further down:

![Bars with the time of one search under the profiler. Splitting texts 1.39 seconds, filling the index 0.24, waiting for the Go program 0.13, reading the files 0.08, everything else 0.03. The bar for reading the files is marked as Milan's suspect.](../images/profile.svg)
*Figure: Milan's suspect takes about four percent. The splitter was not on anybody's list.*

If Milan's weekend had ended with files that are read in no time at all, the search would have been four percent faster. Compare the picture with your paper.

### The profiler changes what it measures

One thing does not fit. The search takes 0.6 seconds, and the profile says 1.9. `cProfile` notes the time at the beginning and end of every call, more than five million of them, and that work takes time too. Functions that are called often look worse than they are, and the manual warns against using the profiler for benchmarks [3].

So let the profile name the suspect, and let the clock decide. `bench_split.py`, which we use below, splits the texts of `big` and does nothing else. With the version in Python it needs about 215 milliseconds for 2,000 texts, so about 280 for 2,639. That is a little less than half of the search. The profile had claimed three quarters.

This number tells you the most you can win. If splitting took no time at all, 600 milliseconds would become 320, and Aimee would be not quite twice as fast. This rule is called **Amdahl's law**: the part that stays as it is limits what the whole can gain. Gene Amdahl argued that way in 1967, about computers with many processors, where the work that cannot be shared out sets the limit [4].

### Asking from time to time

Another kind of profiler does not count calls. It stops the program at short intervals, notes where it is, and lets it go on. A function that takes half the time will be found in half of these samples. That hardly slows the program down, and Go has it built in, with about 100 samples per second [5]. Save this as `query/bench_test.go`:

```go {file=query/bench_test.go}
// go test -bench Split ./query measures how long Split takes for one report.
func BenchmarkSplit(b *testing.B) {
	data, err := os.ReadFile("../big/2015-01-01-report.txt")
	if err != nil {
		b.Skip("make the folder big first: python3 big.py big 2000")
	}
	text := string(data)
	for b.Loop() {
		Split(text)
	}
}
```

Above it belong `package query` and the imports of `os` and `testing`. Go decides itself how often the loop has to run for a steady number:

```console {os=all}
$ go test -run XXX -bench Split -benchtime 5s -cpuprofile cpu.out ./query
...
BenchmarkSplit-4   	  168597	     35503 ns/op
$ go tool pprof -top -focus Split cpu.out
...
      flat  flat%   sum%        cum   cum%
    1120ms 14.87% 14.87%     2460ms 32.67%  strings.FieldsFunc
     610ms  8.10% 22.97%      610ms  8.10%  unicode.IsSpace
     430ms  5.71% 28.69%     1170ms 15.54%  strings.Map
     400ms  5.31% 34.00%      450ms  5.98%  unicode.ToLower
```

`-run XXX` skips the normal tests, because none has that name. One report takes about 36 microseconds. `flat` is what Python calls `tottime`, and `cum` is `cumtime`. A few minutes earlier, with more going on, the same benchmark had needed 64 microseconds. It pays to repeat.

Python 3.15 has a sampling profiler too [6]. Ours is 3.14, and for finding a suspect `cProfile` is enough.

## The processor cache: close is fast

Before we repair the splitter, you should know something about the machine. In chapter @algorithms, you estimated the time by counting steps. Not all steps cost the same.

`grid.rs` adds up a square table of numbers. They lie in memory row after row. One function follows the rows:

```rust {file=grid.rs}
fn by_rows(grid: &[i32], width: usize) -> i64 {
    let mut sum = 0;
    for row in 0..width {
        for column in 0..width {
            sum += grid[row * width + column] as i64;
        }
    }
    sum
}
```

The function `by_columns` is the same with the two `for` lines exchanged. It reads the same numbers, does the same additions, and gets the same sum. `main` measures both with three sizes of table. Predict the difference, then run it:

```console {os="Linux, macOS"}
$ rustc --edition 2024 -O grid.rs
$ ./grid
  width      size  by rows  by columns  (nanoseconds per number)
     50     10 KB     0.24        0.41
    500   1000 KB     0.19        0.50
   5000 100000 KB     0.69        7.96
```

In the large table, the way through the columns takes more than ten times as long, for the same work.

The main memory is slow, seen from the processor. Therefore a processor has a **CPU cache**, a small and fast memory of its own that keeps copies of what was used last. Usually there are several, one behind the other. A description from 2007 gives these waiting times for an Intel processor of its day: about 3 steps of the processor's clock for the first cache, 14 for the second, 240 for the main memory [7]. The numbers have changed since, the staircase has not. On our machine, the first cache holds 48 kilobytes and the second 2 megabytes. `lscpu -C` shows yours on Linux.

The cache never fetches a single number. It takes a whole *line*, usually 64 bytes [7], in the hope that you will want the neighbors too:

![The same table twice. Row by row, one line with sixteen numbers is loaded, and all sixteen are used. Column by column, every step loads another line and uses one of its sixteen numbers.](../images/cache-line.svg)
*Figure: Green is used, yellow was loaded for nothing. A line holds 16 numbers of 4 bytes.*

By rows, one trip to the memory pays for sixteen numbers. By columns, every number needs its own line, and by the time you return to the first row, its line has long been pushed out.

The first two rows of the output are the counter-check. If the cache is the reason, the effect must shrink as soon as the whole table fits into it. It does. A factor of about two is left, because the compiler can add several neighbors with one instruction when they lie side by side.

Programs tend to use data again soon, and to use what lies close to it. This is called **locality**, and the cache is built on it. You help by keeping together what is used together:

- An array of values, such as a `Vec<i32>` in Rust or a slice in Go, is the best case.
- A list in Python holds references. The values themselves lie somewhere on the heap, and each one may need a trip of its own.
- Many small texts, each with its own piece of the heap, are worse than one long text that is read from front to back.

None of this appears in O(n). Both functions are linear. So count steps first, because a better algorithm wins with growing data. Between two ways with equal growth, ask how the data lies.

## One language calls another: Python and Rust

The profile has named the splitter, and in chapter @memory we wrote one in Rust. `make` even builds it. If Python started that program for each text, it would take far too long, so we want Rust's function inside the Python process. What makes this possible is a **foreign function interface**, a way to call functions written in another language.

Python and Rust do not know each other's strings or lists. They meet on neutral ground: the calling rules of C, with plain numbers and addresses. You know these rules from chapter @source-to-machine: which argument goes into which register, and where the result comes back. Nearly every language can speak them.

| | Calls a C function with | Offers a function to C with |
|---|---|---|
| Python | the module `ctypes` [8] | rarely needed |
| Go | `import "C"`, a tool called cgo [9] | `//export` |
| Rust | a block `unsafe extern "C"` | `extern "C"` in front of `fn` |

### A library with Cargo

This time, files of yours will be replaced, so take the steps from chapter @source-to-machine: commit your own work, then make a branch. Copy the whole folder too, so that we can compare old and new later:

```console {os="Linux, macOS"}
$ git add big.py bench.py query/bench_test.go
$ git commit -m "Tools for measuring"
$ git switch -c faster
$ cp -r ../aimee ../before
```

Then copy from the folder `faster` of the repository of examples: `Makefile`, `README.md`, `.gitignore`, `text.py`, `test_splitter.py`, `bench_split.py`, `quick.py` and, into your `splitter/`, the files `Cargo.toml`, `Cargo.lock` and `src/lib.rs`.

```console {os=all}
$ git diff --stat
 .gitignore       |  9 +++++++--
 Makefile         | 13 ++++++++-----
 README.md        |  9 ++++++---
 test_splitter.py | 39 +++++++++++++++++++++++++++++++++------
 text.py          | 38 +++++++++++++++++++++++++++++++++++++-
 5 files changed, 91 insertions(+), 17 deletions(-)
```

One loss is certain: `git diff Makefile` shows your target `check` from the last exercise with a minus. Type or copy its lines to the end of the new `Makefile`, without the minus. **What changed**, in the order in which we read it:

| File | What it does |
|---|---|
| `splitter/src/lib.rs` | new: the splitter as a library, 81 lines |
| `text.py` | loads the library and calls it; the old way is still there |
| `Makefile` | builds the library as `bin/splitter.so`, beside the two programs |

`split.rs` stays, and so does `bin/split`. It reads a text and writes words, which a library cannot do on the command line. Chapter @operating-system uses it.

The splitter will need three libraries from other people, so it becomes a Cargo project. `splitter/Cargo.toml` says what it is made of:

```toml {file=splitter/Cargo.toml}
[lib]
crate-type = ["cdylib"]

[dependencies]
caseless = "=0.2.2"
unicode-normalization = "=0.1.24"
unicode-properties = "=0.1.3"
```

`cdylib` asks for a dynamic library that follows the rules of C. The dependencies fill the gap that chapter @memory left open. `unicode-normalization` joins a letter and its separate accent. `caseless` does what `casefold` does in Python, including `ß` to `ss`. `unicode-properties` knows whether a character is a letter, a number or a mark.

The `=` pins one exact version, and there is a reason. These libraries carry tables of all characters, and Unicode gets a new edition with more characters nearly every year. The tables of these versions are from Unicode 16, like those of Python 3.14. With the newest versions, 17,559 characters that our Python does not know yet were treated differently.

### The first version

The function follows `text.py` line by line. This was our first version of its heart:

```rust
fn split(text: &str) -> String {
    let mut words = String::with_capacity(text.len());
    for part in text.split_whitespace() {
        let part = normalize(part);
        let word = trim(&part);
        if !word.is_empty() {
            words.push_str(word);
            words.push('\n');
        }
    }
    words
}
```

`normalize` and `trim` are short and call the libraries. All words come back as one long text with a line for each, because one text can be handed over with an address and a length. A list of a hundred texts would need a hundred of each.

At the border to C, only simple types are allowed. The address and the length become a struct:

```rust {file=splitter/src/lib.rs}
#[repr(C)]
pub struct Words {
    start: *mut u8,
    length: usize,
}
```

`#[repr(C)]` keeps the fields in this order, as C would. Without it, Rust may arrange them as it likes. Now the function that Python will call:

```rust {file=splitter/src/lib.rs}
#[unsafe(no_mangle)]
pub unsafe extern "C" fn splitter_split(start: *const u8, length: usize) -> Words {
    // SAFETY: the caller promises that these bytes exist.
    let bytes = unsafe { slice::from_raw_parts(start, length) };
    let Ok(text) = str::from_utf8(bytes) else {
        return Words {
            start: ptr::null_mut(),
            length: 0,
        };
    };
    let words = split(text).into_boxed_str();
    Words {
        length: words.len(),
        start: Box::into_raw(words).cast(),
    }
}
```

`no_mangle` leaves the name as it is, so that the outside can find it. Normally the Rust compiler adds something of its own to each name [10]. The word `unsafe` gets [a section to itself](#what-unsafe-means-in-rust). The rest is a translation at the border: bytes become a `&str` after a check that they are valid UTF-8, and the finished words become an address and a length. `Box::into_raw` hands over the ownership. From now on Rust will not clear up this memory by itself, and somebody has to return it by calling the second function, `splitter_free`.

### The Python side

In `text.py`, the old `split` is now called `python_split` and stays. In front of it comes the library:

```python {file=text.py}
class Words(Structure):
    # Like the struct Words in splitter/src/lib.rs, field by field.
    _fields_ = [("start", c_void_p), ("length", c_size_t)]


def load() -> CDLL | None:
    try:
        library = CDLL(str(Path(__file__).parent / "bin" / "splitter.so"))
    except OSError:
        return None
    library.splitter_split.argtypes = [c_char_p, c_size_t]
    library.splitter_split.restype = Words
    library.splitter_free.argtypes = [Words]
    library.splitter_free.restype = None
    return library
```

`CDLL` loads a library into the running process. The four lines below it describe the functions, and nobody checks them. The library contains names and machine code, and no types. If you leave a line out, `ctypes` assumes that the result is a C `int` [8], and half of a 64-bit address is lost on the way. You saw the same trouble with `careless.c` in chapter @source-to-machine.

If there is no library, `load` returns `None`, and Aimee goes on in Python:

```python {file=text.py}
def split(text: str) -> list[str]:
    if LIBRARY is None:
        return python_split(text)
    data = text.encode("utf-8", "surrogatepass")
    result = LIBRARY.splitter_split(data, len(data))
    if result.start is None:
        return python_split(text)
    # string_at makes a copy, so the memory in Rust can go back at once.
    words = string_at(result.start, result.length).decode("utf-8")
    LIBRARY.splitter_free(result)
    return words.split()
```

Such a second way is called a *fallback*. A Python text can contain half a character, which UTF-8 does not allow. `"surrogatepass"` lets it through, Rust refuses it and returns the null pointer, and Python does the work. All other modules still call `split` and notice nothing.

In the `Makefile`, the rule for `bin/splitter.so` stands beside the one for `bin/split`. It calls Cargo and copies the result, whose name differs between Linux and macOS:

```make {file=Makefile}
bin/splitter.so: $(RUST_FILES)
	mkdir -p bin
	cargo build --release --locked --manifest-path splitter/Cargo.toml
	cp splitter/target/release/libsplitter.$(SUFFIX) bin/splitter.so
```

`--locked` insists on the exact versions in `Cargo.lock`.

### The result, and a disappointment

A compiled language, no garbage collection, straight to the processor. How many times faster will it be? Write a number down. `bench_split.py` first makes sure that both versions find the same words in all 2,000 reports, and then measures. This is what we got with our first version:

```console {os=all}
$ python3 bench_split.py big
 fastest   middle  slowest  (milliseconds)
   210.6    227.8    312.2  Python
   213.0    224.7    263.9  Python again
   198.4    208.9    233.1  Rust
```

Seven percent. For that alone, nobody would learn a second language.

"Rust is fast" had been our television. Look at what the first version does for each word: it creates a new small `String`, and for each character it asks three tables, for the accent, for the lower case and for the category. Python does much the same, and its `normalize`, `casefold` and `split` have been written in C all along. So a slow plan in Rust competed with a decent plan in C, and the plan decides.

What would be a better plan? A look at the data helps: 98 of 100 parts consist only of ASCII characters, the old set of 128 without accents. For them the tables are not needed. So `split` gets two ways:

```rust {file=splitter/src/lib.rs}
    for part in text.split(is_space) {
        let start = words.len();
        if part.is_ascii() {
            words.push_str(part.trim_matches(|c: char| !c.is_ascii_alphanumeric()));
            words[start..].make_ascii_lowercase();
        } else {
            words.push_str(trim(&normalize(part)));
        }
        if words.len() > start {
            words.push('\n');
        }
    }
```

A plain part is copied straight to the end of `words` and made lower case where it stands. No small texts are created, no tables are asked, and the program walks through two long rows of bytes from front to back. That is good for the cache, although we did not measure how much each of these changes contributed. The version in the repository looks like this. Build it, and measure:

```console {os="Linux, macOS"}
$ make
$ python3 bench_split.py big
 fastest   middle  slowest  (milliseconds)
   210.6    220.1    396.7  Python
   211.1    214.8    266.0  Python again
    69.9     74.8     88.4  Rust
```

About three times as fast as Python. The slowest Rust run is far below the fastest Python run, so there is no doubt about it. Without `--release`, the same source code needed 340 milliseconds and would have lost.

Of the 75 milliseconds, only about 26 are spent in Rust. In the rest, Python turns the long text into 600,000 words of its own. Even an infinitely fast splitter could not get below that. Amdahl's law holds on the small scale too.

### Are the words still the same?

A special way for the common case is a well-known place for new mistakes. Our forty notes use 69 different characters. Unicode has room for 1.1 million, and a computer does not get bored. The test in `test_splitter.py` tries each one alone, inside a word, at both ends, and in front of a separate accent:

```python {file=test_splitter.py}
def test_every_character(shape):
    different = set()
    for start in range(0, sys.maxunicode + 1, 256):
        examples = [shape.format(chr(code)) for code in range(start, start + 256)]
        # 256 characters at once, and one by one only where something differs.
        together = " ".join(examples)
        if text.split(together) != text.python_split(together):
            different |= {ascii(e) for e in examples if text.split(e) != text.python_split(e)}
    assert sorted(different) == []
```

It found something in our first version: the four characters from U+001C to U+001F. These are old control characters for separating records. Python counts them as white space, and Rust's `split_whitespace` does not. No reader would have found that. The function `is_space` in the loop above adds the four:

```rust {file=splitter/src/lib.rs}
fn is_space(c: char) -> bool {
    c.is_whitespace() || ('\u{1c}'..='\u{1f}').contains(&c)
}
```

Now all characters agree, and so does the accent of chapter @memory:

```console {os="Linux, macOS"}
$ make test
...
51 passed, 3 xfailed in 4.67s
$ python3 -c 'from text import split; print(split("cafe\u0301"))'
['café']
```

For the counter-check, write `text.split_whitespace()` in place of `text.split(is_space)`, and run `make test`. One test must fail. Another test only checks that the library is there at all. Without it, Aimee would quietly use the fallback, everything would work, and nobody would find out why it is slow.

### Every call has a price

We hand over a whole note at a time. What if Python called Rust once for each word? We tried it, with the same 604,000 words: 1,170 milliseconds, more than five times as long as pure Python. Each call has to convert the arguments and the result. Cross the border rarely, and carry a lot each time.

## What unsafe means in Rust

Rust's promise from chapter @memory was that the compiler checks every access to memory. `slice::from_raw_parts(start, length)` cannot be checked. The two numbers come from another language, and whether there really are `length` bytes at `start` is known only to the caller.

For this, Rust has the word **`unsafe`**. It has two uses, and both appear in our function:

- In front of a function, it says: there are conditions here that the compiler cannot check. You must read them before you call.
- In front of a block, it says: I have read the conditions and made sure of them.

A block allows five additional actions, among them following a raw pointer and calling an unsafe function. The borrow checker and all other checks stay on [10]. Without the block, the call is refused. This is `read_byte.rs`, which is wrong on purpose:

```rust {file=read_byte.rs}
fn main() {
    let word = "ladder";
    println!("{}", first_byte(word.as_ptr()));
}
```

```console {os=all}
$ rustc --edition 2024 read_byte.rs
error[E0133]: call to unsafe function `first_byte` is unsafe and requires unsafe block
  --> read_byte.rs:10:20
   |
10 |     println!("{}", first_byte(word.as_ptr()));
   |                    ^^^^^^^^^^^^^^^^^^^^^^^^^ call to unsafe function
...
```

The conditions belong in writing. By custom they stand above the function under the heading "Safety", and a comment with `SAFETY:` in front of each block says why they hold:

```rust {file=splitter/src/lib.rs}
/// Returns the words of a text, or a null pointer if it is not valid UTF-8.
///
/// # Safety
/// `start` must point to `length` bytes that nobody changes during the call.
/// The result must be given to `splitter_free` once, and not used afterwards.
```

Rust would insist on `unsafe` around a call to this function. Python has no such word and does not insist on anything. `free_twice.py` breaks the last condition and gives the same result back two times:

```python {file=free_twice.py}
result = LIBRARY.splitter_split(data, len(data))
LIBRARY.splitter_free(result)
LIBRARY.splitter_free(result)
print("Everything is fine.")
```

Predict what a Python program does then:

```console {os=Linux}
$ python3 free_twice.py
free(): double free detected in tcache 2
Aborted
```

There is no traceback, and `except` cannot catch it. That is the double free of chapter @memory, in a language in which it cannot happen, caused by a line of Python. A panic in Rust ends the same way if it reaches the border: the process is stopped, because Python would not know what to do with it [11].

So keep the dangerous place small. In our library, `unsafe` stands in two functions of a few lines each, and all the work happens in `split`, which is ordinary Rust. In Python, only `split` in `text.py` touches the library, and nobody else sees an address. Whoever reviews this code knows where to begin. If an AI adds an `unsafe` block, ask for the `SAFETY` comment, and check each condition against the callers.

## When to stop

The splitter is three times as fast. Milan does not care about the splitter. Milan cares about the search, so the last measurement is always the whole. And we owe Milan a question that we skipped on the way to Rust: how far would Python alone have got?

Look at the data once more. Most parts of a text are plain words, and `trim` has nothing to cut off there. `isalnum` answers with a single call, written in C, whether a part has only letters and digits. In `quick.py`, this one line replaces the one with `trim`:

```python {file=quick.py}
        # Most parts are letters and digits only, so there is nothing to cut off.
        word = part if part.isalnum() else text.trim(part)
```

```console {os="Linux, macOS"}
$ python3 quick.py big
 fastest   middle  slowest  (milliseconds)
   190.5    196.2    239.6  Python
   122.9    124.0    137.0  quick
    65.5     68.1     76.6  Rust
```

One line, one and a half times as fast, and the words are the same. It is the idea of the way for ASCII: recognize the common case and do little for it. Now the whole search. Make a third copy with `cp -r ../before ../quick` and change that line in `split`, in its `text.py`. There, `trim` stands without `text.` in front. Calculate what you expect, then measure:

```console {os="Linux, macOS"}
$ python3 bench.py "python3 ../before/aimee.py --notes big search ladder" "python3 ../quick/aimee.py --notes big search ladder" "python3 aimee.py --notes big search ladder"
 fastest   middle  slowest  (milliseconds)
   539.6    552.3    577.6  1 python3 ../before/aimee.py --notes big search ladder
   451.4    461.9    571.7  2 python3 ../quick/aimee.py --notes big search ladder
   378.8    387.4    477.0  3 python3 aimee.py --notes big search ladder
```

The library makes the search 1.4 times as fast, and more than half of that gain was to be had with one line of Python. Then we tried the same with our forty notes:

```console {os="Linux, macOS"}
$ python3 bench.py "python3 ../before/aimee.py --notes collection search ladder" "python3 ../quick/aimee.py --notes collection search ladder" "python3 aimee.py --notes collection search ladder"
 fastest   middle  slowest  (milliseconds)
    48.1     51.0     66.1  1 python3 ../before/aimee.py --notes collection search ladder
    47.9     51.5     54.1  2 python3 ../quick/aimee.py --notes collection search ladder
    52.0     54.3     63.7  3 python3 aimee.py --notes collection search ladder
```

With forty notes, the version with the library is slower by a few milliseconds. Loading `ctypes` and the library costs more than the fast splitting saves. Nobody will feel it, but it belongs in the report.

Was it worth it? Put both sides on paper:

| | One line of Python | Library in Rust |
|---|---|---|
| A search in 2,000 notes | 0.09 seconds less | 0.16 seconds less |
| 20 searches a day, for a year | about 11 minutes | about 20 minutes |
| A search in forty notes | the same | a little slower |
| Work | a minute | an afternoon |
| To maintain | nothing | three dependencies, one of theirs, and all updates |
| To build Aimee | nothing new | Rust on every computer |
| Dangerous places | none | two functions with `unsafe`, for good |

We built the right column first because we wanted to show you how two languages meet. In your own project, begin on the left, with the cheapest thing that could work, and measure before you go on.

For Milan alone, the library was hardly worth it. For a service that splits the notes of many people all day, which is where Aimee is going, it looks better. Security people decide in the same way. They ask how likely the damage is and how large, and compare that with the price of the protection. Otherwise they lock the window of an empty garage while the front door stands open. The chapter ["Assessing Risks"](https://github.com/rbe/security-book/blob/main/chapters/risks/content/risks.md) of the Security Book shows how to put such a list in order.

Before you start, write down a goal: "a search in 2,000 notes takes less than half a second". The line in Python has reached this one. When a goal is reached, stop. Without a goal there is always one more function to polish. Stop as well when the profile has become flat, with no single function standing out, and when the next step would make the code hard to read. Otherwise go on in this order:

1. **Do not do the work.** Aimee builds the whole index anew for every search. No splitter, however fast, beats an index that is still there from the last time.
2. **Choose a better algorithm or data structure,** as in chapters @algorithms and @data-structures.
3. **Do the same work faster,** as in this chapter. It gains a fixed factor, and it costs the most to maintain.

The first point is waiting for a program that keeps running between two searches, and that comes soon.

> **Remember:** Set a goal, measure the whole, change one thing, measure the whole again. If the gain is not clear, take the change back.

## Exercise: the next suspect

### Part A: predict and look (10 minutes)

The splitter has been dealt with. Order these by the time they take in the new Aimee, before you look: reading the files, waiting for the Go program, `build`, `split`. Then run the profiler with `-s tottime` on the search in `big`.

### Part B: another line of Python (30 minutes)

`quick.py` asks each part whether it is plain. There is another question, and it helps more: have we seen this part before?

1. How many parts do the 2,000 reports have, and how many *different* ones? Guess first. Then count, with `normalize(text).split()` and a set.
2. `trim` is a pure function in the sense of chapter @styles. What may you therefore do with its answers? The module `functools` has something ready-made for it.
3. Write your version as `cached_split` in a new file `cached.py`, modeled on `quick.py`. Compare its words with those of `python_split` first, for all of `big`, with `assert`. Then measure all four versions with `compare`.
4. Predict what happens if you put both ideas in one line, `isalnum` first. Measure that too.

### Part C: decide (10 minutes)

Milan's goal is half a second for a search in 2,000 reports. With which version would you have stopped, and what would you tell Milan about the others? Give your answer in three sentences with at least two measured numbers. Then name one thing about the folder `big` that makes your line from part B look better than it would be with real reports.

### Part D: let an AI try (15 minutes)

Give an AI `index.py` and ask for a faster `build`. Before you run its answer, write down how much of the search `build` takes, and what it could gain at best. Then check the result: the same index, the same tests, and a benchmark with a twin.

<details>
<summary>Hints for the solution</summary>

**Part A.** Our profile, shortened:

```text
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.122    0.122    0.289    0.289 index.py:5(build)
      620    0.120    0.000    0.120    0.000 {method 'poll' of 'select.poll' objects}
   601568    0.106    0.000    0.106    0.000 {method 'add' of 'set' objects}
     2639    0.041    0.000    0.080    0.000 text.py:53(split)
```

`build` leads, together with the `add` that it calls 600,000 times. Then comes the wait for Go. No single function takes most of the time any more.

**Part B.** There are about 604,000 parts and only 2,433 different ones. The same inputs always give the same result, so an answer that was worked out once can be kept. `cache` does that, with a dictionary inside:

```python {file=cached.py}
trim = cache(text.trim)
```

```console {os="Linux, macOS"}
$ python3 cached.py big
CacheInfo(hits=601567, misses=2433, maxsize=None, currsize=2433)
 fastest   middle  slowest  (milliseconds)
   193.2    200.1    259.8  Python
   123.9    129.3    131.4  quick
    87.8     89.8    106.7  cached
    66.2     71.1    109.7  Rust
```

`misses` counts how often `trim` really ran. This line leaves Rust only a third ahead. Both ideas together were slower than `cache` alone on our machine, about 96 milliseconds: the question with `isalnum` now costs more than the look into the dictionary that it saves.

**Part C.** One possible answer: with the line from `quick.py`, a search took 0.46 seconds, which reaches the goal, so we would have stopped there. The library brings it to 0.39 seconds, for three dependencies and `unsafe`. The folder `big` is mixed from forty notes, so its words repeat far more often than in real reports, and a cache lives from repetition. This one also never forgets anything. In a program that runs for weeks, it needs a limit, which `lru_cache` has.

**Part D.** `build` without the splitting takes about 0.2 seconds under the profiler, and less without it. Typical suggestions are `defaultdict`, `setdefault`, or going through `set(split(text))`, so that a word that occurs twice in a note is added only once. Whether that helps, your benchmark says.

</details>

### How to check your solution

- Beside each measured number stands your prediction.
- Part B: the `assert` passes before anything is measured. For the counter-check, use `part.isascii()` in place of `part.isalnum()` in `quick.py`. The `assert` must fail, because `shed.` is ASCII and has a full stop.
- The gain is larger than the difference between twins, in the column "fastest" and in the column "middle".
- `make test` still ends with `51 passed, 3 xfailed`.

## Summary

- Guesses about running time fail. A profiler names the suspect, a benchmark convicts it.
- A running time is a range. Measure many times and in turn, look at the fastest and the middle run, and compare a version with itself.
- The part that you do not improve limits the gain of the whole.
- Memory is slow, the cache is fast and works in lines. Data that is used together should lie together.
- Through the rules of C, one language calls another. Nobody checks the types there, and each call has a price.
- `unsafe` marks the places where a person takes over from the compiler. Keep them few, small and explained.
- A faster language does not repair a slow plan. Try the cheapest change first: one line of Python won more than half of what the library won.

Milan's search now takes 0.4 seconds, and the way of reading files is still the simple one. The old freezer has been switched off. The peas were eaten the same evening, under the light of the television.

### Review questions

1. A colleague reports that a change makes a program four percent faster, measured once before and once after. What do you ask?
2. A function takes 30 percent of the running time. By what factor can the whole program become faster if you improve only this function?
3. Why does `cProfile` make `trim` look worse than it is?
4. Two functions add up the same numbers with the same number of steps, and one takes ten times as long. What is a likely reason, and how do you test it?
5. An AI has rewritten a slow Python function in Rust and says that it is now "up to 50 times faster". What do you check, and in which order?

<details>
<summary>Answers</summary>

1. How large the spread is, that is, what comes out when the old version is compared with itself. Without many runs in turn, four percent can be chance.
2. By at most 1 / 0.7, about 1.4, even if the function takes no time at all.
3. It adds a little work to each call, and `trim` is called almost 800,000 times.
4. One jumps around in memory, and the cache does not help it. Repeat the measurement with data that is small enough for the cache. The difference should shrink.
5. First, whether the results are the same, at the edges too. Then whether the function takes a large share of the whole. Then the running time of the whole program with your data, against a twin. At the end, what the new code costs: dependencies, `unsafe`, the build.

</details>

### New terms

profiler, benchmark, CPU cache, locality, foreign function interface, Amdahl's law. Short explanations are in the glossary (chapter @glossary).

### What comes next

In every language so far, you wrote a file, translated or started it, and looked at what came out. Between a change and its effect there was always a pause. Smalltalk abolished the pause in the 1970s: there the program is already running while you write it, and an error message is a place where you can go on typing. Chapter @smalltalk is a visit to that workshop.

## Sources {-}

1. Donald E. Knuth: "Structured Programming with go to Statements", Computing Surveys, volume 6, number 4, December 1974, page 268, <https://www.gwern.net/doc/cs/algorithm/1974-knuth.pdf>
2. Python documentation, "timeit", <https://docs.python.org/3/library/timeit.html>
3. Python documentation, "The Python Profilers", <https://docs.python.org/3.14/library/profile.html>
4. Gene M. Amdahl: "Validity of the single processor approach to achieving large scale computing capabilities", AFIPS Spring Joint Computer Conference, 1967, <https://www3.cs.stonybrook.edu/~rezaul/Spring-2019/CSE613/reading/Amdahl-1967.pdf>
5. Russ Cox, Shenghou Ma: "Profiling Go Programs", The Go Blog, <https://go.dev/blog/pprof>
6. Python documentation, "What's new in Python 3.15", section "Tachyon", <https://docs.python.org/3/whatsnew/3.15.html>
7. Ulrich Drepper: "Memory part 2: CPU caches", LWN.net, 2007, <https://lwn.net/Articles/252125/>
8. Python documentation, "ctypes: A foreign function library for Python", <https://docs.python.org/3/library/ctypes.html>
9. Go documentation, "cgo", <https://pkg.go.dev/cmd/cgo>
10. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Unsafe Rust", <https://doc.rust-lang.org/book/ch20-01-unsafe-rust.html>
11. The Rustonomicon, "Foreign Function Interface", <https://doc.rust-lang.org/nomicon/ffi.html>

Milan, the sailing club, the freezer and all reports in `big` are invented.
