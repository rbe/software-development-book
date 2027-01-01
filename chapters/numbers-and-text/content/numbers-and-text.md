# Numbers and text in the machine

**Learning goal:** After this chapter you can explain why 0.1 + 0.2 is not exactly 0.3 and why "Müller" turns into garbage, and you avoid both in your own programs.

**Prerequisites:** chapter @functions-and-lists. You need your folder `aimee` with the finished `aimee.py`. Go, Rust and a C compiler are needed only in [the section on integers](#integers-and-overflow).

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8, Rust 1.93.1 and GCC 15.2.0, all from the packages of Ubuntu. On 1 January 2027, the programs also passed their tests on macOS and Windows, the programs in C on Windows only under WSL. The steps for installing and typing there are taken from the manuals, and nobody has followed them by hand. State: December 2026.

## Müller, twice: the same word, stored differently

The stove has been cold for a week. You have taken Thursday morning off, because Müller is coming to repair it, between 8 and 10. You made coffee for two. At half past eleven you drink the second cup yourself and call.

"We were there yesterday," says the voice on the phone. "Nobody opened. We had told you about the new day."

They had, and you had written it down. To see what went wrong, start with your state from chapter @functions-and-lists. Put your own notes aside with `mv notes.txt my-notes.txt`, and copy `notes.txt` from the folder `numbers-and-text` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into your folder. It has eight notes. Then ask Aimee:

```console {os=all}
$ python3 aimee.py find Müller
2026-05-04 Müller repairs the stove on Thursday, 14 May.
Found: 1
```

That is what you saw on Wednesday evening. Now look at everything:

```console {os=all}
$ python3 aimee.py list
1 The bike lock code is in the blue folder.
2 2026-05-04 Müller repairs the stove on Thursday, 14 May.
3 2026-03-02 Café by the station: closed on Monday.
4 2026-05-11 Müller called: comes on Wednesday, not Thursday!
...
```

Note 4 has the same name in it. You typed the name in note 2, and you copied the one in note 4 from an old invoice, to be sure of the spelling. Take the two words out of the notes and compare them. The name is the second word of each note, so it has index 1:

```python
>>> from aimee import read_notes
>>> notes = read_notes()
>>> typed = notes[1].split()[1]
>>> copied = notes[3].split()[1]
>>> typed, copied
('Müller', 'Müller')
>>> typed == copied
False
>>> len(typed), len(copied)
(6, 7)
```

On the screen, they are the same word. For the machine, one of them is a character longer. The search did nothing wrong. It compared what is stored, and you compared what is drawn.

This chapter is about that gap. A computer stores neither names nor prices nor days. It stores numbers of a limited size, and everything else is an agreement about how to read them. As long as everybody keeps to the same agreement, you never notice it. Then the first real invoice arrives.

These faults have an unpleasant habit: they do not show with the data you make up yourself. `Buy milk` and `240` work under any agreement. You meet them months later, when nobody remembers how the program came about. The code of an AI has the same blind spot, because it is usually tried out with a sample such as "John" and 10.0, and it runs without a hitch until a customer is called Müller.

## Bits and bytes

A **bit** is the smallest piece of information a computer stores: it is either 0 or 1. One bit can answer one question with yes or no. For anything else you need several.

Each additional bit doubles the number of possible patterns. Two bits have four: 00, 01, 10, 11. Three have eight. A **byte** is a group of eight bits, and it has 2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 = 256 patterns. Memory and files are counted in bytes.

To read a byte as a number, give every bit a value, as at school, where the places of a decimal number are worth 1, 10, 100. Here each place is worth twice as much as the one to its right. Add up the places where there is a 1:

![One byte with the bits 0 1 0 0 1 1 0 1. The places are worth 128, 64, 32, 16, 8, 4, 2 and 1. Three arrows lead to three readings: the number 77, which is 64 + 8 + 4 + 1, the character M, and a dark gray.](../images/one-byte.svg)
*Figure: Nothing in the byte says which reading is right. The program that reads it has to know.*

The first M of Müller, a price of 77 and one dark gray dot in a photo are the same byte. You can ask Python for the different readings:

```python
>>> bin(77)
'0b1001101'
>>> 0b1001101
77
>>> chr(77)
'M'
>>> ord("M")
77
```

`0b` announces a number in binary form, that is, with only the digits 0 and 1. `chr` gives the character for a number, `ord` the number for a character.

Eight digits for one byte are tiring to read. So people write bytes in *hexadecimal* form, with sixteen digits: 0 to 9, then a to f for 10 to 15. One such digit stands for four bits, two of them for a whole byte:

```python
>>> hex(77)
'0x4d'
>>> 0x4d == 77
True
```

4 × 16 + 13 is 77. You have seen this notation already. A color such as `#4d4d4d` on a web page is three bytes, for the amounts of red, green and blue.

What does a file look like from this side? If you open it with `"rb"`, for *read binary*, Python hands you the bytes and makes no text of them:

```python
>>> data = open("notes.txt", "rb").read()
>>> data[:8]
b'The bike'
>>> data[0]
84
```

The `b` in front says that these are bytes. Python shows a byte as a letter where it can, because that is easier to read. Behind each letter there is a number, and `data[0]` shows it: 84 stands for `T`. So a text file is a row of numbers, too. "Text" is what the editor makes of it.

> **Remember:** A byte means nothing by itself. It means what the program that reads it takes it for.

### Flags: several answers in one number

If one bit answers one question, a single number can answer several. May this file be read, written, added to? Give each question a place of its own:

```python
>>> READ, WRITE, APPEND = 0b001, 0b010, 0b100
>>> mode = WRITE | APPEND
>>> bin(mode)
'0b110'
>>> mode & APPEND
4
>>> mode & READ
0
```

A bit with a meaning of its own is a **flag**. `|` puts a 1 wherever at least one of the two numbers has one, so it collects flags. `&` puts a 1 only where both have one, so it asks for a flag: 0 means no, anything else means yes. A third operator, `<<`, moves the bits to the left. `1 << 2` is 4, the same as `0b100`, and many programs number their flags that way.

You typed such a line in chapter @first-program: `os.O_APPEND|os.O_CREATE|os.O_WRONLY` hands three answers to Go in one number. The `0o644` behind it is made of flags too, three bits for each digit: 6 is `110`, read and write, and 4 is `100`, only read. The price is that a bare number such as 6 explains nothing, so give your own flags names.

## Integers and overflow

An **integer** is a whole number, positive, negative or zero. One byte has 256 patterns, so it can hold the numbers from 0 to 255 and no others. For larger numbers, several bytes are taken together:

| Size | Go | Rust | From | To |
|---|---|---|---|---|
| 1 byte, not negative | `uint8` | `u8` | 0 | 255 |
| 1 byte | `int8` | `i8` | -128 | 127 |
| 4 bytes | `int32` | `i32` | -2,147,483,648 | 2,147,483,647 |
| 8 bytes | `int64` | `i64` | about -9.2 × 10¹⁸ | about 9.2 × 10¹⁸ |

If negative numbers are wanted, half of the patterns go to them. Such a type is called *signed*, and the 32 in `i32` is the number of its bits. The usual agreement for them is the **two's complement**: the first place counts negative. In a signed byte it is worth -128 instead of 128, and the others stay as they were. So `1000 0000` is -128, `1111 1111` is -128 + 127 = -1, and the largest number is `0111 1111`, which is 127.

Two billion sounds like plenty. Let us see how long it lasts. A program should count the milliseconds until a reminder is due: days times 24 hours times 60 minutes times 60 seconds times 1000. For 25 days that makes 2,160,000,000, a little over the limit of 4 bytes. What happens?

### In C: anything

For this experiment you need a new language. **C** is older than the other three, and much of what runs below them is written in it, the usual Python interpreter included. In this book, C comes in where it shows a problem clearly, because it checks very little.

**Linux:** The C compiler is there already. On Ubuntu, `rustc` brought it along, because Rust needs its linker. Without Rust, install it with `sudo apt install gcc`.

**macOS:** It came with Apple's developer tools, which you installed for Rust with `xcode-select --install`.

**Windows:** Visual Studio has one called `cl`. Open the "Developer Command Prompt" from the Start menu, go to your folder and compile with `cl days.c` [1]. The options of `cc` in this section do not work there. You can also just read along, because no later section of this chapter builds on it.

On Linux and macOS the compiler answers to the name `cc`, for *C compiler*:

```console {os="Linux, macOS"}
$ cc --version
cc (Ubuntu 15.2.0-16ubuntu1) 15.2.0
...
```

The program is short. It is in the folder `numbers-and-text` of the repository, like all programs of this chapter:

```c {file=days.c}
// FAULTY on purpose: the result may not fit into an int.
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    int days = atoi(argv[1]);
    int milliseconds = days * 24 * 60 * 60 * 1000;
    printf("%d days = %d milliseconds\n", days, milliseconds);
}
```

You can read most of it. `#include` fetches tools, as `import` does. `argv` holds the words from the command line, and `atoi` makes a number from a word. In front of each variable stands its type, and `int` has 4 bytes on today's usual computers. `printf` puts the numbers in place of each `%d`.

C is compiled like Rust, and `-o` names the finished program. Predict the second and the third answer:

```console {os="Linux, macOS"}
$ cc days.c -o days
$ ./days 24
24 days = 2073600000 milliseconds
$ ./days 25
25 days = -2134967296 milliseconds
$ ./days 50
50 days = 25032704 milliseconds
```

This is an **overflow**: the result of a calculation does not fit into the space that is reserved for it. The upper bits are lost, and the rest is read as if nothing had happened. Imagine a mileage counter in an old car with too few digits. After the last number it starts again at the beginning. In two's complement, that is the smallest negative number: add 1 to `0111 1111`, and you get `1000 0000`.

The reminder in 25 days is due before it was set. Somebody will notice that. The one in 50 days is worse: 25 million milliseconds look like a good answer, and they are about seven hours.

It gets stranger. In C, an overflow of a signed integer is *undefined behavior*: the language makes no promise at all about what the program does then [2]. The compiler may assume that it never happens. This program asks whether `n + 1` is greater than `n`:

```c {file=grows.c}
    int n = atoi(argv[1]);
    int next = n + 1;
    if (next > n) {
        printf("%d is greater than %d\n", next, n);
    } else {
        printf("%d is NOT greater than %d\n", next, n);
    }
```

Compile it twice, once as usual and once with `-O2`, which asks for a faster program. Give it the largest `int` there is:

```console {os="Linux, macOS"}
$ cc grows.c -o grows
$ ./grows 2147483647
-2147483648 is NOT greater than 2147483647
$ cc -O2 grows.c -o grows
$ ./grows 2147483647
-2147483648 is greater than 2147483647
```

Read the last line again. The compiler reasoned that `n + 1` is always greater than `n`, since overflows do not happen, and it threw the question out. The source code is the same, and the answer is the opposite. So you cannot find such a fault by reading the lines carefully, and a test of the slow version says nothing about the fast one.

The compiler can help if you ask it to. This option builds checks into the program [3]:

```console {os="Linux, macOS"}
$ cc -fsanitize=undefined days.c -o days
$ ./days 25
days.c:7:9: runtime error: signed integer overflow: 25 * 86400000 cannot be represented in type 'int'
25 days = -2134967296 milliseconds
```

File, line, reason. It still calculates nonsense, but it says so. On macOS, `cc` is the compiler clang, which multiplies one step after the other. Its report names other numbers and the same mistake.

### In Go: wrapped, but always the same

The core of `days.go`, with the same size of 4 bytes:

```go {file=days.go}
	days := int32(number)
	milliseconds := days * 24 * 60 * 60 * 1000
	fmt.Println(days, "days =", milliseconds, "milliseconds")
```

```console {os=all}
$ go run days.go 25
25 days = -2134967296 milliseconds
```

The number is just as wrong, and Go gives no message either. But Go's rules say exactly what comes out, and they forbid the compiler the trick with `n + 1` [4]. The wrong result is the same every time, so you can find it. Written as people usually write Go, the program has no problem, because the ordinary `int` has 8 bytes on today's computers.

### In Rust: it depends on how you build it

```rust {file=days.rs}
    let milliseconds = days * 24 * 60 * 60 * 1000;
    println!("{days} days = {milliseconds} milliseconds");
```

```console {os="Linux, macOS"}
$ rustc --edition 2024 days.rs
$ ./days 25

thread 'main' (703) panicked at days.rs:5:24:
attempt to multiply with overflow
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
$ rustc -O --edition 2024 days.rs
$ ./days 25
25 days = -2134967296 milliseconds
```

A *panic* is Rust's emergency stop: a message, and the program ends. (Your number after `main` will be another one.) With `-O`, the option for a fast program, the check is left out, and Rust wraps around like Go [5]. That surprises people who have heard that Rust is safe. Rust does not prevent this mistake in a finished, fast program. It does promise that the result is defined, and it offers a way to ask:

```rust {file=days_checked.rs}
    match days.checked_mul(24 * 60 * 60 * 1000) {
        Some(milliseconds) => println!("{days} days = {milliseconds} milliseconds"),
        None => println!("{days} days are too many for this program."),
    }
```

You know `Some` and `None` from the map with the drinks. `checked_mul` multiplies and returns `None` if the result does not fit, in every kind of build:

```console {os="Linux, macOS"}
$ rustc -O --edition 2024 days_checked.rs
$ ./days_checked 25
25 days are too many for this program.
```

### In Python: no limit, for a price

```python
>>> 25 * 24 * 60 * 60 * 1000
2160000000
>>> 2 ** 100
1267650600228229401496703205376
```

`**` means "to the power of". Python takes as many bytes as the number needs, so its integers do not overflow [6]. That costs time and memory, and most programs never notice. The limit comes back as soon as a number leaves Python, for example for a file or a database where somebody has reserved 4 bytes for it.

| | An integer that does not fit |
|---|---|
| C, signed | no rule at all, anything may happen |
| Go | wraps around, always in the same way |
| Rust | stops the program, or wraps around if built with `-O` |
| Python | does not occur |

A number that did not fit into its place cost the first Ariane 5 rocket. Its story is in chapter @operations, with other famous failures.

For your own programs, two habits are enough. Take the 8-byte type unless there is a reason against it. And test with the largest value that can really come, as well as with the 5 that comes to mind first.

## Floating-point numbers: why 0.1 + 0.2 is not 0.3

In chapter @building-blocks, Python calculated this:

```python
>>> 0.1 + 0.2
0.30000000000000004
>>> 0.1 + 0.2 == 0.3
False
```

It looks like a mistake in Python. Try to write one third as a decimal number, and you will see what is behind it: 0.3, 0.33, 0.333. However many digits you spend, a little is missing. Three does not go into ten without a remainder, and therefore the decimal system has no exact place for a third.

The computer has the same trouble with other numbers. It has only 0 and 1, so the places after the point are worth 1/2, 1/4, 1/8, 1/16 and so on. A half, a quarter or 0.75 can be built from them exactly. A tenth cannot. The best you can do is 1/16 + 1/32 + 1/256 + 1/512 and so on, forever:

| Pieces | Sum so far |
|---|---|
| 1/16 | 0.0625 |
| + 1/32 | 0.09375 |
| + 1/256 | 0.09765625 |
| + 1/512 | 0.099609375 |

At some point the space is used up. The usual **floating-point number** has 8 bytes, that is 64 bits, and it keeps the first 53 binary digits of the number, together with the place of the point [7]. The point can move, and hence the name: the same 8 bytes can hold the width of a hair in meters or the distance to a star, each with about 16 decimal digits and no more. Python's `float`, Go's `float64` and Rust's `f64` all work this way.

Numbers of this kind are not new. The engineer Konrad Zuse completed the Z3 in Berlin in 1941, a machine of about 2,400 relays that was controlled by a program. It calculated in binary and with floating-point numbers of 22 bits each [8].

So `0.1` in your program is a number very close to a tenth. Python shows a short form of it, unless you ask for 20 digits after the point:

```python
>>> f"{0.1:.20f}"
'0.10000000000000000555'
>>> f"{0.2:.20f}"
'0.20000000000000001110'
>>> f"{0.3:.20f}"
'0.29999999999999998890'
```

An `f` before the quotes makes a *formatted string*: Python puts a value where the curly brackets are. After the colon you say what it should look like, here `.20f`, with 20 digits after the point. And there is the whole riddle. The stored 0.1 and 0.2 are a little too large, the stored 0.3 is a little too small. The sum of the first two lands on the next number above, and `==` sees two different numbers.

Every language that uses these numbers has this effect [7]. Some hide it when they print. In Go, `fmt.Println(0.1 + 0.2)` even shows `0.3`, because Go works out constants exactly before the program runs [4]. Put 0.1 and 0.2 into variables, and it shows `0.30000000000000004` too.

### Where it hurts

The error is tiny, about one part in ten million billion. For the length of a shelf, forget it. It becomes serious in two places. The first is the question "equal?". Predict what this loop does, before you save it as `tenths.py`:

```python
total = 0.0
while total != 1.0:
    total += 0.1
    print(total)
```

Ten steps, you would think. Have Ctrl and C ready:

```console {os=all}
$ python3 tenths.py
...
0.8999999999999999
0.9999999999999999
1.0999999999999999
1.2
...
```

It steps over 1.0 and never comes back. So never compare calculated floating-point numbers with `==` or `!=`. Ask whether they are close enough, or whether a limit has been passed:

```python
>>> import math
>>> math.isclose(0.1 + 0.2, 0.3)
True
```

The second place is where digits are cut off or added up in large amounts, and that means money. A price of 19.99 should become cents:

```python
>>> 19.99 * 100
1998.9999999999998
>>> int(19.99 * 100)
1998
>>> round(19.99 * 100)
1999
```

`int` cuts off everything after the point. One cent is gone, and only for some prices: with 20.50 everything is fine. An AI that is asked for "price in cents" likes to write exactly this line. Test it with 19.99.

`round` helps here, but the clean way is not to let the error in at all. Keep money as an integer in cents. Or take decimal numbers, which Python's standard library has ready. They calculate as you do on paper, and they are slower [9]:

```python
>>> from decimal import Decimal
>>> Decimal("0.1") + Decimal("0.2")
Decimal('0.3')
```

Mind the quotes. `Decimal(0.1)` without them receives the number after the damage is done, and faithfully keeps all of it.

Tiny errors add up when a program runs for long. In chapter @operations, a tenth of a second that was cut off a little too early has deadly consequences.

| You have | Take |
|---|---|
| things that are counted, money in cents, numbers of notes | integers |
| money with rules for rounding, taxes | `Decimal`, made from strings |
| measurements, percentages, averages | floating-point numbers, compared with a tolerance |

> **Careful:** An identification number, such as that of a customer or a parcel, is not a number to calculate with. Store it as a string. As a floating-point number, `9007199254740993` silently becomes `9007199254740992`, and leading zeros are lost even with integers.

## Character encoding: Unicode and UTF-8

A character is stored as a number, but as which one? An early American standard called ASCII gave the numbers from 0 to 127 to the letters A to Z, large and small, the digits, the punctuation and some control signs. 77 is `M`, and it still is today.

There is no `ü` in it, and no `é` and no `ł`. A byte has room for 256 numbers, however, so everybody used the upper half for the characters they needed. A Western European computer took 252 for `ü`. A Greek or Russian one put its own letters in the same places. Such an agreement about which bytes stand for which characters is a **character encoding**. There were dozens, and a file does not say which one it was written in.

**Unicode** ended this by giving a number of its own to every character of every script, once for the whole world. Version 18 of September 2026 has 172,808 of them [10]. Such a number is a *code point*, written in hexadecimal with `U+` in front: `M` is U+004D, `ü` is U+00FC.

The numbers go far beyond 255, so one byte is no longer enough. Four bytes for each character would do, but then an English text would be four times as long and full of zeros. In September 1992, Ken Thompson and Rob Pike found a better way. They worked it out over dinner, on a placemat in a diner in New Jersey. Two days later, their whole operating system, Plan 9, was running with it [11]. It is called **UTF-8**, and it takes one to four bytes for each character [12]:

| Characters | Bytes in UTF-8 | Example |
|---|---|---|
| ASCII | 1, the same byte as in ASCII | `M` is `4d` |
| most other letters of Europe, Hebrew, Arabic | 2 | `ü` is `c3 bc` |
| most of the rest, such as Chinese, or the sign `€` | 3 | `€` is `e2 82 ac` |
| rarer characters and most emoji | 4 | |

The first row made it a success: every old ASCII file is already a valid UTF-8 file. And bytes below 128 occur only for ASCII characters. If you see a byte above that, you know it belongs to a longer group.

In Python, `str` holds characters and `bytes` holds bytes, and you go from one to the other by naming the encoding:

```python
>>> "Müller".encode("utf-8")
b'M\xc3\xbcller'
>>> b'M\xc3\xbcller'.decode("utf-8")
'Müller'
```

`encode` makes bytes from characters, `decode` makes characters from bytes. `\xc3` is Python's way of showing a byte that is no ASCII character.

### How Müller turns into garbage

Now decode the same bytes with the agreement of an old Windows computer, Windows-1252, in which every byte is one character:

```python
>>> "Müller".encode("utf-8").decode("cp1252")
'MÃ¼ller'
```

![Three rows. At the top the six characters of Müller. An arrow leads from each one to its byte, from the ü to two bytes, c3 and bc. Below, every single byte is read as a character of Windows-1252, and from c3 and bc come an A with a tilde and the sign for one quarter.](../images/two-readings.svg)
*Figure: The bytes in the middle are undamaged. Only the lower reading is wrong.*

You have seen this on letters, invoices and parcel labels. Remember the look of it: `Ã` followed by an odd sign means that UTF-8 was read as something else. Now the opposite direction. Predict it: the file is in the old encoding, and your program reads it as UTF-8.

```python
>>> "Müller".encode("cp1252")
b'M\xfcller'
>>> b'M\xfcller'.decode("utf-8")
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xfc in position 1: invalid start byte
```

An error, and that is the better case. In UTF-8 not every row of bytes makes sense, so a wrong file is usually noticed. The old encodings accept almost everything and hand you nonsense without a word. Some programs neither stop nor guess, and show a `�` in place of what they could not read. If that is saved, the original byte is lost for good, whereas `Ã¼` can still be turned back.

That leads to three rules:

1. Name the encoding wherever text enters or leaves your program. This is why `encoding="utf-8"` has been in Aimee since the first day. Without it, Python 3.14 takes whatever the computer is set to, which on Windows is often not UTF-8. From Python 3.15 on, UTF-8 is the default [13]. Your program may still meet an older Python.
2. Write UTF-8, always. For reading, find out what you have been given.
3. Do not repair the garbage by replacing `Ã¼` with `ü`. Look for the place where the wrong encoding was named, and correct it there.

Go and Rust have made the second rule part of the language: their source code and their strings are UTF-8. So `len` in Go counts bytes, and `len("Müller")` is 7. Cutting a text in Go counts bytes too. The `é` of `Café` takes two of them, and a cut after the first leaves half a letter. That was the riddle at the end of chapter @ai-as-tutor. When you compare lengths between languages, or an AI translates a program for you, look at what is being counted.

### Look at it the way the machine does

For all doubts about a text you need a tool that shows what is really there. Save it as `look.py`:

```python {file=look.py}
# Look at a text the way the machine does: one character per line.
import sys
import unicodedata

for char in " ".join(sys.argv[1:]):
    code = f"U+{ord(char):04X}"
    data = char.encode("utf-8").hex(" ")
    print(code, data, unicodedata.name(char, "no name"), sep="  ")
```

`:04X` asks for a hexadecimal number with at least four digits. `sep="  "` puts two spaces between the values. `unicodedata` belongs to the standard library and knows the official name of each character. First the word that you typed yourself:

```console {os=all}
$ python3 look.py Mül
U+004D  4d  LATIN CAPITAL LETTER M
U+00FC  c3 bc  LATIN SMALL LETTER U WITH DIAERESIS
U+006C  6c  LATIN SMALL LETTER L
```

Now open `notes.txt`, copy the first three letters of `Müller` from the fourth line, and paste them behind `look.py`. Do not type them:

```console {os=all}
$ python3 look.py Mül
U+004D  4d  LATIN CAPITAL LETTER M
U+0075  75  LATIN SMALL LETTER U
U+0308  cc 88  COMBINING DIAERESIS
U+006C  6c  LATIN SMALL LETTER L
```

There is the seventh character. The name on the invoice has a plain `u`, followed by two dots that are a character of their own and are drawn on top of the letter before them. Unicode allows both ways and declares them to be the same [14]. Which of the two you get depends on the program that wrote the text.

## Working with strings: cut, join, compare, format

You have used most tools for strings already. Here they are together, with their traps:

| Task | Example | Result |
|---|---|---|
| cut out a piece | `"2026-05-14"[:4]` | `'2026'` |
| cut at a character | `"tea,milk".split(",")` | `['tea', 'milk']` |
| join | `", ".join(["tea", "milk"])` | `'tea, milk'` |
| replace | `"7,5".replace(",", ".")` | `'7.5'` |
| begins with? | `"notes.txt".startswith("notes")` | `True` |
| two digits after the point | `f"{7.5:.2f}"` | `'7.50'` |
| at least two digits, zeros in front | `f"{5:02}"` | `'05'` |

All of them leave the old string alone and give you a new one. Whoever cuts should know that `[:4]` counts code points. Cut the copied `Müller` after two of them, and you get `Mu`. The dots stay behind.

### Compare what is meant

Two texts that mean the same can differ in three ways: in the characters for an accent, in capital letters, and in what sticks to the word. Each has its own remedy.

To *normalize* a text means to choose one of several equal forms and to turn all others into it. For accents, Unicode defines two such forms. *NFC* puts letters and accents together wherever there is a character for that, and *NFD* takes them apart [14]. It does not matter much which one you choose, as long as both sides of the comparison get the same:

```python
>>> import unicodedata
>>> copied = "Mu\u0308ller"
>>> copied == "Müller"
False
>>> unicodedata.normalize("NFC", copied) == "Müller"
True
```

`\u0308` in a string stands for the character U+0308, so that you can write down what you cannot type.

For capital letters you know `lower`. There is a relative that is made for comparing. A German street sign in capital letters shows why it exists:

```python
>>> "STRASSE".lower() == "Straße".lower()
False
>>> "STRASSE".casefold() == "Straße".casefold()
True
```

`casefold` turns `ß` into `ss`, which `lower` leaves alone because `ß` is a small letter already. Its result is meant for comparing [15]. Do not show it to people or store it instead of the text, because nobody can turn `strasse` back into the word that was written. It has a price as well: "Maße" (measures) and "Masse" (mass) become the same word. For a search, one hit too many is better than one too few.

### The module text.py

Aimee gets a file of its own for this, a *module*, as Python calls a file whose functions others can import. Whoever compares words will use it, today `find` and `words`, later the whole search. Save it as `text.py`:

```python {file=text.py}
# Words from texts, so that the same word is always stored the same way.
import unicodedata


def normalize(text):
    return unicodedata.normalize("NFC", text).casefold()
```

The third difference is what sticks to a word. `string.punctuation` knew only ASCII, so the curly quotation mark at the end of note 6 stayed attached: `find ladder` works, `find back` gives nothing. You could add the curly ones to the list, then the French ones, then the Spanish question mark that stands on its head. You know from chapter @functions-and-lists where that leads. So turn it around, and say what may stand at the end of a word:

```python {file=text.py}
def trim(part):
    # Cut both ends until a letter or a digit comes.
    # The first letter of a category: L letter, N number, M mark.
    start = 0
    while start < len(part) and unicodedata.category(part[start])[0] not in "LN":
        start += 1
    end = len(part)
    while end > start and unicodedata.category(part[end - 1])[0] not in "LNM":
        end -= 1
    return part[start:end]
```

Unicode puts every character into a category. `category("ü")` is `'Ll'`, a small letter, and `category("”")` is `'Pf'`, a closing punctuation mark. The first letter is enough for us. The marks are the combining characters such as the two dots. Some scripts cannot do without them, and so a word may end with one. Both loops ask first whether there is anything left. For a part such as `?!`, they meet, and `part[start:end]` is empty.

Cutting into words remains as it was, with the two new functions in it:

```python {file=text.py}
def split(text):
    words = []
    for part in normalize(text).split():
        word = trim(part)
        if word != "":
            words.append(word)
    return words
```

Now connect it to `aimee.py`. Delete `clean_word` and `split_words`, and also `import string`. Below the other imports comes:

```python {file=aimee.py}
from text import normalize, split
```

`find` normalizes the word it is looking for and splits every note with the new function:

```python {file=aimee.py}
def find(notes, word):
    wanted = normalize(word)
    hits = []
    for note in notes:
        if wanted in split(note):
            hits.append(note)
    return hits
```

In `count_words`, `split_words(note)` becomes `split(note)`. And in `main`, the case for `find` now hands over the trimmed word, so that `find "back!"` still works:

```python {file=aimee.py}
        case ["find", word]:
            # Accept exactly one word, also when there are quotes around several.
            wanted = split(word)
            if len(wanted) != 1:
                sys.exit("I can look for one word at a time.")
            hits = find(read_notes(), wanted[0])
```

The rest of the case stays. Then comes the question from the beginning of the chapter:

```console {os=all}
$ python3 aimee.py find Müller
2026-05-04 Müller repairs the stove on Thursday, 14 May.
2026-05-11 Müller called: comes on Wednesday, not Thursday!
Found: 2
$ python3 aimee.py find STRASSE
2026-04-20 Die Straße zum Bahnhof ist gesperrt.
Found: 1
```

As a counter-check, `find banana` must still say `Found: 0`, and so must `find Mull`. Notice what we did *not* change: `add` still writes the note exactly as you gave it. Only the comparison works with the normalized form.

**Is everything in its place?** `text.py` holds `normalize`, `trim` and `split`. In `aimee.py` follow one another `read_notes`, `add_note`, `find`, `count_words` and `main`, while `clean_word`, `split_words` and `import string` are gone. Then this must come out:

```console {os=all}
$ python3 aimee.py words
5 the
3 on
2 in
2 müller
...
```

If not, compare your files with the finished ones in the folder [`numbers-and-text`](https://github.com/rbe/software-development-examples/tree/main/numbers-and-text) of the repository. The finished `aimee.py` has one function more, `date_of`, which comes [further down](#aimee-sorts-by-date).

> **Remember:** Keep the original, and compare a normalized copy. What you throw away while saving is gone, and tomorrow you may want to compare in another way.

## Characters that look alike

Normalizing solves the case in which two spellings are the same text by definition. There is another case. Look at these two lines:

```python
>>> "paypal" == "pаypаl"
False
>>> from text import normalize
>>> normalize("paypal") == normalize("pаypаl")
False
```

Type them, and you will get `True`. The word on the right contains two characters that are not on your keyboard. Here is what `look.py` says about its first two:

```console {os=all}
$ python3 look.py pа
U+0070  70  LATIN SMALL LETTER P
U+0430  d0 b0  CYRILLIC SMALL LETTER A
```

The Latin `a` and the Cyrillic `а` come from different scripts and are different letters that happen to look the same in most fonts. Unicode calls such characters *confusable* and uses this very word as an example [16]. No normalization makes them equal, and that is right: in a Russian text, replacing them would be damage.

For your notes this is rarely more than a nuisance. In an address it can be a trap, because somebody can register a name that looks like your bank's and belongs to somebody else. Browsers and registries have rules against it, but you should not count on your eyes. The chapter ["The Mail That Is in a Hurry"](https://github.com/rbe/security-book/blob/main/chapters/urgent-mail/content/urgent-mail.md) of the Security Book draws the practical conclusion: do not judge the address in a message at all. Go to the site on your own way, through your bookmark or the app.

Then there are characters that look like nothing:

| Character | Looks like | Where you catch it | What `split()` does |
|---|---|---|---|
| U+00A0, no-break space | a space | web pages, word processors | cuts there |
| U+200B, zero width space | nothing at all | web pages | does not cut, the word stays "different" |
| U+FEFF, byte order mark | nothing at all | start of files from some Windows programs | stays at the first word |

`trim` removes the last two if they are at the end of a word, because they are neither letters nor digits. In the middle of a word they remain, and Aimee will not find it. We leave it at that. A program that silently repairs everything will sooner or later repair something that was meant.

What you need is the suspicion. When two texts look equal and the computer insists that they are not, it is right. Run `look.py` on both. The same goes for a program that you copied from a web page or a chat: a curly quotation mark or an invisible space in the source code gives a `SyntaxError` at a line that looks perfect.

## Dates and time zones

The two notes about the stove begin with a date, and so do most of the others. It would be good to see them in the order of time. Predict what sorting does with dates as they are written in Germany, day first:

```python
>>> sorted(["14.5.2026", "2.6.2026", "1.12.2025"])
['1.12.2025', '14.5.2026', '2.6.2026']
```

`sorted` gives you a new list in order. The result looks right only as long as you do not know that December 2025 is there by luck. Take `"31.12.2024"`, and it ends up last. Strings are compared from the left, and the day is the least important part. Besides, `03/04/2026` is the third of April in London and the fourth of March in New York.

There is a notation without these troubles: year, month, day, each with leading zeros, as in `2026-05-14`. It is in the international standard ISO 8601, and the rules for dates on the Internet build on it [17]. The most important part stands first, so sorting it as a string sorts it by time. Whenever you write a date for a program, in a file or in the name of a file, write it like this.

### Aimee sorts by date

A note *may* begin with a date, so Aimee has to find out whether it does. This goes into `aimee.py`, in front of `find`:

```python {file=aimee.py}
def date_of(note):
    # The date at the start, such as 2026-05-14, or "" if there is none.
    start = note[:10]
    digits = start[:4] + start[5:7] + start[8:]
    if len(digits) == 8 and digits.isdigit() and start[4] + start[7] == "--":
        return start
    return ""
```

It takes the first ten characters, puts the eight places for digits together, and checks those and the two hyphens. For a short note, the slices are shorter too, so the first question is false, and `and` does not ask the rest. The case for `list` uses it:

```python {file=aimee.py}
        case ["list"]:
            # Notes without a date come first, in the order of the file.
            notes = sorted(read_notes(), key=date_of)
            for number, note in enumerate(notes, start=1):
                print(number, note)
```

`key=date_of` hands over the function itself, without brackets, so it is not called here. `sorted` calls it for each note and sorts by what it returns. The empty string comes before every date. Notes with the same key keep the order they had.

```console {os=all}
$ python3 aimee.py list
1 The bike lock code is in the blue folder.
2 Drill bits are in the red tin.
3 2025-12-28 Buy a new calendar.
4 2026-03-02 Café by the station: closed on Monday.
...
7 2026-05-04 Müller repairs the stove on Thursday, 14 May.
8 2026-05-11 Müller called: comes on Wednesday, not Thursday!
```

`date_of` accepts `2026-02-30`, since it checks only the form. For real dates, use the standard library, which knows the calendar:

```python
>>> from datetime import date
>>> date(2026, 12, 24) - date(2026, 5, 14)
datetime.timedelta(days=224)
>>> date.fromisoformat("2026-02-30")
ValueError: day 30 must be in range 1..28 for month 2 in year 2026
```

A `timedelta` is a length of time. How a program catches this `ValueError` and goes on is shown in chapter @files-and-errors.

### What time is it, and where?

A birthday is a day, and that is all. An appointment is a moment, and to find a moment you need a place as well. When a video call begins at 18:30 in Berlin, what does the clock show for the friend in New York?

```python
>>> from datetime import datetime, timedelta, UTC
>>> from zoneinfo import ZoneInfo
>>> berlin = ZoneInfo("Europe/Berlin")
>>> call = datetime(2026, 7, 20, 18, 30, tzinfo=berlin)
>>> print(call.astimezone(ZoneInfo("America/New_York")))
2026-07-20 12:30:00-04:00
>>> print(call.astimezone(UTC))
2026-07-20 16:30:00+00:00
```

**Windows:** The system has no list of time zones that Python can use. Install the package `tzdata` first, with `python3 -m pip install tzdata` [18].

*UTC* is the time that all time zones refer to. It has no summer time. `+02:00` or `-04:00` behind a time is the distance from it, and with this distance a time is a definite moment. A `datetime` without a time zone is called *naive* [19]. It says "18:30" and leaves open where, and Python lets you calculate with it all the same.

A time zone is more than a distance, because the distance changes. In Germany it was one hour until the night of 29 March 2026, and two hours after it. Predict the last line: the oven timer was set for 24 hours at eight in the evening on 28 March.

```python
>>> start = datetime(2026, 3, 28, 20, 0, tzinfo=berlin)
>>> end = start + timedelta(hours=24)
>>> print(end)
2026-03-29 20:00:00+02:00
>>> print(end.astimezone(UTC) - start.astimezone(UTC))
23:00:00
```

Python moved the hands of the clock by 24 hours, and only 23 hours had passed, because one was skipped in the night. Neither is wrong. "The same time tomorrow" and "in 24 hours" are two different wishes, and on two days of the year you find out which one your program fulfills.

| You store | Store it as |
|---|---|
| when something happened | the moment in UTC, and convert it only for showing |
| an appointment in the future | the local time and the name of the zone, such as `Europe/Berlin`, because the rules may change until then |
| a birthday, a day in a diary | the date alone, without a time |

Inside, computers often keep a moment as a single number, the seconds since the beginning of 1970 in UTC. Here the overflow returns. Older systems store it in a signed integer of 4 bytes, whose largest value you know:

```python
>>> print(datetime.fromtimestamp(2147483647, UTC))
2038-01-19 03:14:07+00:00
```

One second later it overflows [20]. Today's usual systems take 8 bytes, but devices live long, and somewhere there is a heating controller that will believe on that Tuesday that it is 1901.

## Exercise: the guest list from the old computer

You have inherited a guest list, `guests.txt`, and nobody knows on which computer it was written. Copy it from the folder `numbers-and-text` of the repository, together with `words.txt`. You also need `look.py` and `text.py` from this chapter.

### Part A: read it wrong, then right (15 minutes)

1. Show the file with `cat guests.txt`. What do you notice?
2. At the prompt, read it with three encodings. Before each one, write down whether you expect an error, garbage or names:

   ```python
   >>> open("guests.txt", encoding="utf-8").read()
   >>> open("guests.txt", encoding="cp437").read()
   >>> open("guests.txt", encoding="cp1252").read()
   ```

3. Which of the three outcomes is the most dangerous one, and why?
4. Write the names into a new file `guests-utf8.txt` in UTF-8. The old one has 30 bytes. Predict how many the new one will have, and check it.

### Part B: find the doubles (10 minutes)

`words.txt` has eight words. To the eye, two of them occur twice. For the machine, all eight are different. Find out with `look.py` what distinguishes each pair. Which pair becomes equal through `normalize`, and which one does not?

### Part C: in the right order (25 minutes)

Write a program `guests.py` that prints the guests in alphabetical order, one per line. Begin with `sorted(names)` and look at where Åsa ends up. Then write a function `sort_key(name)`, and hand it over with `key=`, so that Å is sorted like A and é like e. The names on the screen keep their accents. You have met everything you need: NFD, categories, `casefold`.

<details>
<summary>Hints for the solution</summary>

**Part A.** `cat` shows a replacement sign in five places, or whatever your terminal makes of a byte that is no UTF-8. Reading as UTF-8 stops with a `UnicodeDecodeError`. `cp437`, another old encoding, gives `'Zoδ\nJosΘ\n┼sa\nUte\nMⁿller\nChloΘ\n'` without any complaint. `cp1252` gives the names. The second outcome is the dangerous one: no message, and the garbage would be saved.

How do you know that `cp1252` is right? The file does not say so. *You* know that a guest is more likely to be called Zoë than Zoδ. This is the reason why an encoding should be handed over along with the file.

To convert, read with the old encoding and write with the new one:

```python
>>> names = open("guests.txt", encoding="cp1252").read()
>>> with open("guests-utf8.txt", "w", encoding="utf-8") as file:
...     file.write(names)
...
30
>>> len(open("guests-utf8.txt", "rb").read())
35
```

`write` reports 30 characters. In the old encoding, each was one byte. Five of them take two bytes in UTF-8, so the file has 35.

**Part B.** One `café` has `U+00E9`, the other an `e` with `U+0301` behind it. `normalize` makes them equal. One `paper` has a Cyrillic letter in second place, and `normalize` leaves it alone, because it is another letter. At the prompt:

```python
>>> from text import normalize
>>> words = open("words.txt", encoding="utf-8").read().split()
>>> normalize(words[0]) == normalize(words[4])
True
>>> normalize(words[5]) == normalize(words[7])
False
```

**Part C.** `sorted(names)` puts Åsa last, behind Zoë, because the number of `Å` is larger than that of every ASCII letter. One possible key takes the letters apart and leaves out the marks:

```python {file=guests.py}
def sort_key(name):
    # Take the letters apart and leave out the accents.
    plain = ""
    for char in unicodedata.normalize("NFD", name):
        if unicodedata.category(char)[0] != "M":
            plain += char
    return plain.casefold()
```

The rest of the program reads the names and sorts them:

```python {file=guests.py}
with open("guests.txt", encoding="cp1252") as file:
    names = file.read().split()

for name in sorted(names, key=sort_key):
    print(name)
```

Are you finished? For an English or German reader, yes. In Swedish, `Å` is a letter of its own that comes after Z, so there the first version was right. There is no order that suits everybody. You have to know who is reading.

</details>

### How to check your solution

- In part A, three predictions stand next to three outcomes, and `guests-utf8.txt` has 35 bytes. Counter-check: `cat guests-utf8.txt` shows all accents, `cat guests.txt` does not.
- In part B, you can name the code points that differ, for both pairs.
- In part C, the program prints Åsa, Chloé, José, Müller, Ute, Zoë. Counter-check: leave out `key=`, and Åsa must move to the end. If it does not, your test would not have noticed a missing key.
- Finally, bring back your notes with `mv my-notes.txt notes.txt`, and search for a word with an accent or an umlaut.

## Summary

- Everything in the machine is bits, in groups of eight. What a byte means is decided by whoever reads it. A flag is a single bit with a meaning, set with `|` and asked for with `&`.
- Integers have a fixed size in C, Go and Rust. If a result does not fit, C promises nothing, Go wraps around, and Rust stops or wraps around, depending on how it was built.
- Floating-point numbers are built from halves, quarters, eighths. A tenth does not fit, so 0.1 + 0.2 lands next to 0.3. Do not compare with `==`, and count money in cents.
- Unicode gives every character a number, UTF-8 turns the number into one to four bytes. Garbage appears when somebody writes with one encoding and reads with another.
- The same word can be stored in different ways. Normalize both sides before you compare, and keep the original.
- Write dates as `2026-05-14`, and store past moments in UTC.

A good set of test data for any program that touches numbers and names: 19.99, the largest number that can occur, Müller in both spellings, STRASSE, an empty string, 29 February. It takes a minute, whether the program is yours or an AI's.

Müller came again the following week. It was a Wednesday, and this time Aimee showed both notes.

### Review questions

1. A counter is stored in one byte without a sign. It stands at 255 and is increased by 1. What does it show, and which language would have told you?
2. Why is `0.5 + 0.25 == 0.75` true, but `0.1 + 0.2 == 0.3` false?
3. A letter begins with "Dear Mrs. MÃ¼ller". What happened, and where do you look for the fault?
4. An AI has written a function that opens a file with `open(name)`. It works on your computer. What do you add, and why?
5. Why does Aimee normalize for the search, but not when it stores the note?

<details>
<summary>Answers</summary>

1. It shows 0, because 256 does not fit. Rust stops with a message, unless it was built with `-O`. In Go and C it happens silently.
2. A half and a quarter can be stored exactly, and so can their sum. A tenth, a fifth and three tenths can only be stored nearly, and the small errors do not cancel out.
3. Text written as UTF-8 was read as Windows-1252 or a similar encoding. The bytes were fine. Look for the place where the text was read, and name UTF-8 there.
4. `encoding="utf-8"`. Without it, the result depends on the settings of the computer and on the version of Python.
5. The normalized form has lost something, such as capital letters or an `ß`. For comparing, that is intended. The note itself belongs to you and stays as you wrote it.

</details>

### New terms

bit, byte, flag, integer, two's complement, overflow, floating-point number, character encoding, Unicode, UTF-8. Short explanations are in the glossary (chapter @glossary).

### What comes next

Every program in this chapter has trusted that the file is there, that it can be read, and that the disk has room for one more line. One wrong byte is enough to stop Aimee with a `UnicodeDecodeError`, and if the power fails while it is writing, nobody knows what is in the file afterwards. Chapter @files-and-errors deals with the day on which that happens. Your notes also move from one long file into a folder of their own.

## Sources {-}

1. Microsoft, C++ documentation, "Walkthrough: Compile a C program on the command line", <https://learn.microsoft.com/en-gb/cpp/build/walkthrough-compile-a-c-program-on-the-command-line>
2. GNU Autoconf manual, "Basics of Integer Overflow", <https://www.gnu.org/software/autoconf/manual/autoconf-2.69/html_node/Integer-Overflow-Basics.html>
3. GCC documentation, "Program Instrumentation Options", <https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html>
4. The Go Programming Language Specification, "Integer overflow" and "Constants", <https://go.dev/ref/spec#Integer_overflow>
5. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Data Types", <https://doc.rust-lang.org/book/ch03-02-data-types.html>
6. Python documentation, "Built-in Types", section "Numeric Types", <https://docs.python.org/3/library/stdtypes.html>
7. Python tutorial, "Floating-Point Arithmetic: Issues and Limitations", <https://docs.python.org/3/tutorial/floatingpoint.html>
8. IEEE Computer Society, Computer Pioneers, "Konrad Zuse", <https://history.computer.org/pioneers/zuse.html>
9. Python documentation, "decimal: Decimal fixed-point and floating-point arithmetic", <https://docs.python.org/3/library/decimal.html>
10. The Unicode Consortium, "Unicode 18.0.0", 16 September 2026, <https://www.unicode.org/versions/Unicode18.0.0/>
11. Rob Pike: "UTF-8 history", e-mail of 30 April 2003, <https://www.cl.cam.ac.uk/~mgk25/ucs/utf-8-history.txt>
12. F. Yergeau: RFC 3629, "UTF-8, a transformation format of ISO 10646", 2003, <https://www.rfc-editor.org/rfc/rfc3629.html>
13. Inada Naoki: PEP 686, "Make UTF-8 mode default", <https://peps.python.org/pep-0686/>
14. Unicode Standard Annex #15, "Unicode Normalization Forms", <https://www.unicode.org/reports/tr15/>
15. Python documentation, "Unicode HOWTO", section "Comparing Strings", <https://docs.python.org/3/howto/unicode.html>
16. Unicode Technical Standard #39, "Unicode Security Mechanisms", <https://www.unicode.org/reports/tr39/>
17. G. Klyne, C. Newman: RFC 3339, "Date and Time on the Internet: Timestamps", 2002, <https://www.rfc-editor.org/rfc/rfc3339.html>
18. Python documentation, "zoneinfo: IANA time zone support", <https://docs.python.org/3/library/zoneinfo.html>
19. Python documentation, "datetime: Basic date and time types", <https://docs.python.org/3/library/datetime.html>
20. GNU Gnulib manual, "Avoiding the year 2038 problem", <https://www.gnu.org/software/gnulib/manual/html_node/Avoiding-the-year-2038-problem.html>

The stove, the guests and all notes are invented.
