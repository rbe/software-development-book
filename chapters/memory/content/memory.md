# Memory: where the data lives

**Learning goal:** After this chapter you can cause three typical memory errors in C, explain them with a drawing, and show how Rust rejects them, two of them before the program exists.

**Prerequisites:** chapters @functions-and-lists and @files-and-errors. You need your folder `aimee`, the folder `collection` in it, and the C compiler from chapter @numbers-and-text.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS on a 64-bit PC (x86-64) with gcc 15.2.0 (called `cc` there), clang 21.1.8, valgrind 3.26.0, Rust 1.93.1, Go 1.26.8 and Python 3.14.4. Faulty C programs have no fixed result: other compilers, options and systems give other outputs, and where we saw differences, the text names the compiler and the options. On 1 January 2027, the programs also passed their tests on macOS and Windows, the programs in C on Windows only under WSL. The steps for installing and typing there are taken from the manuals, and nobody has followed them by hand. State: December 2026.

## The word that was too long: a first buffer overflow

Bruno from the ground floor programmed elevators for thirty years, in C. You tell him about Aimee, and what interests him most is how it cuts a note into words. "In Python?", he asks, in the tone of somebody who has been told that the soup comes from a packet. The next evening he brings you a splitter of twenty lines. It reads text and prints one word per line, and it is very fast.

"No word in your collection has more than fourteen characters", he says. "I counted. I gave it sixteen."

He is right about the fourteen. Make a folder `splitter` in `aimee`, and copy `splitter/split.c` into it from the folder `memory` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). All other programs of this chapter lie beside it and go directly into `aimee`.

```c {file=splitter/split.c}
int main(void) {
    char word[16];
    int length = 0;
    int c;
    while ((c = getchar()) != EOF) {
        if (!isspace(c)) {
            word[length] = tolower(c);
            length++;
        } else if (length > 0) {
            word[length] = '\0';
            puts(word);
            length = 0;
        }
    }
    return 0;
}
```

`char word[16]` reserves sixteen places of one byte each. They have the numbers 0 to 15. `getchar` delivers one byte of the input at a time, or `EOF` at the end. A byte that is no space goes to the next free place. At a space, the word is complete, and `puts` prints it.

The `'\0'` is a byte with the value 0. C does not store how long a string is. It writes a zero behind the last character, and everybody who reads the string goes on until the zero comes. So a word of fourteen characters needs fifteen places.

Build it and give it a note. The `<` sends a file into the input of a program, the opposite of the `>` you know:

```console {os="Linux, macOS"}
$ cd splitter
$ cc split.c -o split-c
$ ./split-c < ../collection/2026-01-19-dentist.txt
dentist
the
dentist
moved
...
```

It gets through all forty notes without trouble. Then a letter about the insurance of your car arrives from Germany, and you write a new note. Save it as `new.txt` in `aimee`, with an Enter at the end, because Bruno's program prints a word only when a space or the end of a line follows:

```text
Pay the Kraftfahrzeughaftpflichtversicherung by Friday.
```

That is one word, it is in daily use, and it has 36 letters. Predict what happens to letter number 17:

```console {os=Linux}
$ ./split-c < ../new.txt
pay
the
kraftfahrzeughaftpflichtversicherung
by
friday.
*** stack smashing detected ***: terminated
Aborted
```

This is odd. The long word is printed correctly, and so are the two after it. The program does all of its work and dies at the very last step, in a place that has nothing to do with long words.

You have just seen a **buffer overflow**. A *buffer* is a piece of memory with a fixed size in which a program collects data. The overflow happens when a program writes beyond its end. C does not ask whether place 16 exists. It calculates where that place would be and writes there, over whatever is stored in it.

### Whether it crashes is a matter of luck

Try words of other lengths, and you will find that the crash is not reliable at all. These are our results with three ways of building the same source code:

| Longest word | `cc` | `cc -O2` | `clang` |
|---|---|---|---|
| 15 letters, fits | fine | fine | fine |
| 16 to 24 letters | no message | no message | no message |
| 25 letters | stops at the end | stops at the end | no message |
| 36 letters | stops at the end | stops at the end | no message |

Sixteen letters are already one too many, because of the zero. The program writes where it must not, and nobody says a word. Writing beyond the end is *undefined behavior*, which you know from the overflow of integers: the language promises nothing. A crash is the lucky case.

The message about the "smashed stack" does not come from C itself. Ubuntu's gcc builds a guard into such functions: a secret value is placed behind the buffer when the function begins, and it is compared when the function ends [1]. If it has changed, the program is stopped. That explains the late death. It also explains why the first few letters too many go unnoticed: here they landed in unused bytes in front of the guard.

### What the neighbor gets

Usually the bytes behind a buffer are not unused. To see this in a way that does not depend on luck, we put the neighbor there ourselves. A `struct` in C is a package of several variables that lie one behind the other in memory. This one holds a word and how often it was counted:

```c {file=neighbor.c}
struct entry {
    char word[16];
    int count;
};
```

The rest of the program sets the count to 3 and copies a word from the command line, again without asking whether it fits:

```c {file=neighbor.c}
    struct entry entry;
    entry.count = 3;

    int i = 0;
    while (argv[1][i] != '\0') {
        entry.word[i] = argv[1][i];
        i++;
    }
    entry.word[i] = '\0';
    printf("%s: %d times\n", entry.word, entry.count);
```

No line after the second one mentions `count`. Predict the three counts. The words have 9, 16 and 17 letters:

```console {os="Linux, macOS"}
$ cd ..
$ cc neighbor.c -o neighbor
$ ./neighbor telescope
telescope: 3 times
$ ./neighbor incomprehensible
incomprehensible: 0 times
$ ./neighbor electrocardiogram
electrocardiogram: 109 times
```

![Two rows of memory boxes. In the upper one, the word telescope and its zero lie in the places 0 to 9, and behind place 15 lies count with the value 3. In the lower one, electrocardiogram fills the places 0 to 15, its last letter m lies in count, and count is 109.](../images/overflow.svg)
*Figure: The seventeenth letter has no place of its own. It lands in the first byte of `count`, and an `m` read as a number is 109.*

In the second case, only the zero at the end was too much. It turned the 3 into a 0. No crash, no message, and a wrong number that you will discover weeks later, in a part of the program that is entirely correct. When a value changes and no line changes it, think of a neighbor.

One more trial. With `cc -O2 neighbor.c`, the last command answers `3 times` here, although the memory was overwritten just the same. The compiler remembered the 3 and did not look again, since nobody had changed `count` as far as it could see. With `clang`, it says 109 with and without `-O2`. The same source code gives different answers, and none of them is guaranteed.

### The same mistake in Rust

Here is the core of `neighbor.rs`. It has the same struct with sixteen places, and it makes the same mistake:

```rust {file=neighbor.rs}
    let mut i = 0;
    for letter in word.bytes() {
        entry.word[i] = letter;
        i += 1;
    }
    println!("{word}: {} times", entry.count);
```

```console {os="Linux, macOS"}
$ rustc --edition 2024 neighbor.rs
$ ./neighbor telescope
telescope: 3 times
$ ./neighbor electrocardiogram

thread 'main' (383) panicked at neighbor.rs:13:9:
index out of bounds: the len is 16 but the index is 16
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

Rust compares the index with the length before every such access, also when built with `-O`. The program stops at the first letter that has no place, in the line where the mistake is, and `count` is never touched. Python and Go do the same check. You know it as `IndexError`.

Note what the compiler did *not* do: it built this program without complaint, because it cannot know how long your word will be. If the wrong index stands in the source code itself, as in `word[16] = b'm'`, it does refuse: `error: this operation will panic at runtime`. So with an overflow, Rust turns silent damage into a loud stop. The other two mistakes in this chapter it will not even let you build.

Bruno's program looks tidy, passes every test with the collection, and is wrong. So does much C that an AI writes. Neither reading nor testing helps you there without a picture of what lies where in memory, and the next sections draw it.

## Addresses and pointers

The **computer memory** in which a running program keeps its data is a very long row of bytes. When the power goes, its content is gone, which is the difference from the disk. Every byte has a number, its **address**. When you write `price = 35` in C, the compiler reserves four bytes somewhere in this row, and `price` is your name for that place.

In C you can ask for the address. A **pointer** is a variable whose value is an address:

```c {file=pointer.c}
    int price = 35;
    int *where = &price;
    printf("%d is stored at %p\n", *where, (void *)where);
    double_it(&price);
    printf("Now it is %d\n", price);
```

| Written | Read as |
|---|---|
| `&price` | the address of `price` |
| `int *where` | `where` is a pointer, and at its address lies an `int` |
| `*where` | what lies at the address in `where` |

`%p` prints an address, and `(void *)` before it is a formality. The function above `main` receives an address and changes what lies there:

```c {file=pointer.c}
void double_it(int *price) {
    *price = *price * 2;
}
```

```console {os="Linux, macOS"}
$ cc pointer.c -o pointer
$ ./pointer
35 is stored at 0x7ffd4819252c
Now it is 70
```

Your address will be another one, and it changes at every start. It is a number in hexadecimal, and nothing about it is mysterious. Think of the coat check in a theater. You hand in the coat and get a tag with a number. The tag is small, you can copy the number for a friend, and whoever shows it gets at the coat. But the tag is not the coat, and it does not know whether the coat is still there. Remember that last part.

Now you can also read `word[16]` as C reads it: take the address where `word` begins, go sixteen places further, and use what is there. How many places were reserved plays no part in this calculation.

Pointers are not a specialty of C. Every language needs them inside, because copying a long list for each function call would be slow. The languages differ in what they let you do with them. In C you may calculate with addresses, keep them as long as you like, and turn any number into one.

## Stack and heap

A program needs memory for two kinds of data. Some lives only as long as a function runs. Some must stay longer, or nobody knows in advance how large it will be. There is an area for each.

The **call stack** holds the variables of the functions that are running at the moment. Each call puts a block on top, with room for its variables. When the function returns, its block is taken off, and the caller's block is on top again. You know the effect from recursion: every call has its own variables, and too many waiting calls end in a `RecursionError`. Reserving memory there costs almost nothing, but the size of each block should be known when the program is built.

The **heap** is the area for everything else. The program asks for a piece of a certain size, gets its address, and may keep it across any number of calls. In C you ask with `malloc`, short for *memory allocation*, and you return the piece with `free`. This program shows where things are:

```c {file=where.c}
int main(void) {
    int number = 1;
    char *title = malloc(12);
    printf("number in main   %p\n", (void *)&number);
    inner();
    printf("title in main    %p\n", (void *)&title);
    printf("title points to  %p\n", (void *)title);
    free(title);
}
```

The function `inner` has a variable `number` of its own and prints its address. Which of the four addresses will lie close together?

```console {os="Linux, macOS"}
$ cc where.c -o where
$ ./where
number in main   0x7ffc4594f05c
number in inner  0x7ffc4594f034
title in main    0x7ffc4594f060
title points to  0x555967485010
```

Three are neighbors at `0x7ffc...`: they are on the stack. The two variables called `number` have different addresses, so they really are two variables, as the rule about scope said. The last address is far away, on the heap. `title` itself, the pointer, lies on the stack. The twelve bytes that it leads to lie on the heap.

This is the usual arrangement in all our languages. A `Vec` in Rust, a slice in Go: a small part with an address and a length, and the contents on the heap. In the usual Python, almost all values lie on the heap, even numbers.

The heap raises a question that the stack does not have. A block on the stack disappears when its function returns. Who clears up the heap, and when? If somebody does it too early, a pointer leads to a place that belongs to somebody else. If nobody does it, the program uses more and more memory until the computer runs out. That is a **memory leak**. Every language needs an answer, and the rest of this chapter compares three of them.

## Value and reference

In chapter @building-blocks, a variable that was assigned to another one was independent afterwards. In chapter @functions-and-lists, a list that was handed to a function was *not* copied. Now you can see that both follow from one rule. Predict the last answer:

```python
>>> drinks = ["tea", "water"]
>>> order = drinks
>>> order.append("coffee")
>>> drinks
['tea', 'water', 'coffee']
>>> order is drinks
True
```

A **reference** leads to a value that is stored elsewhere. It is a pointer with fewer rights: you can follow it, but you cannot calculate with it. In Python, every variable holds a reference. `order = drinks` copies the reference, so there are two tags for one coat. `is` asks whether two names lead to the same value, while `==` asks whether the values are equal.

And the numbers? They work in the same way, but nobody can change a number. `price = price + 1` makes a new number and lets the name lead to it. The other name still leads to the old one. The same holds for strings. So the thing to watch is the difference between *changing a value* and *pointing the name at another one*:

```python
>>> own = drinks.copy()
>>> own.append("milk")
>>> order = ["juice"]
>>> drinks
['tea', 'water', 'coffee']
```

`append` changed the copy, and the assignment moved only the name `order`. Neither touches `drinks`. Mind that `copy` copies one level: if a list contains lists, both copies lead to the same inner ones. `copy.deepcopy` from the standard library copies everything.

Go makes a difference between kinds of data. This is the heart of `share.go`:

```go {file=share.go}
	price := 35
	other := price
	other = 240

	drinks := []string{"tea", "water"}
	order := drinks
	order[0] = "coffee"
	fmt.Println(price, other, drinks, order)
```

```console {os=all}
$ go run share.go
35 240 [coffee water] [coffee water]
```

A number is copied. So is a slice, but a slice is only that small part with address and length, and both copies lead to the same contents. If you `append` to one of them, it may move to a larger place and part from the other, or it may not. That depends on whether there was room left. In Go, use only the result of `append` afterwards, and forget the old slice.

What does the same step do in Rust, with `let order = drinks;`? It does something that neither of the other two does. It needs one more section of preparation.

## Three ways to break memory in C

In C, you clear up yourself. This is **manual memory management**: for each `malloc`, the program must call `free` exactly once, after the last use. "Exactly once" and "after the last use" are two chances for a mistake, and the buffer that is too small is the third. You will now break each rule, with the Rust version beside it.

### The tools that look for you

You cannot find these mistakes by watching for crashes. There are tools that watch every access. The first is built in by the compiler. You know its brother `-fsanitize=undefined`. The new one is called AddressSanitizer, and `-g` makes it name the lines of your source code [2]:

```console {os="Linux, macOS"}
$ cd splitter
$ cc -g -fsanitize=address,undefined split.c -o split-check
$ ./split-check < ../new.txt
split.c:11:17: runtime error: index 16 out of bounds for type 'char [16]'
...
==1831==ERROR: AddressSanitizer: stack-buffer-overflow on address 0x7b616a4f0030 ...
WRITE of size 1 at 0x7b616a4f0030 thread T0
    #0 0x55a0a79465d7 in main /home/you/aimee/splitter/split.c:11
...
    [32, 48) 'word' (line 6) <== Memory access at offset 48 overflows this variable
...
$ cd ..
```

The full report fills a screen. Three things in it matter: the kind of the mistake after `ERROR`, the first line below it that names one of *your* files, and the variable. The program was stopped at the first letter too many, long before the guard would have noticed.

The second tool, **valgrind**, needs no special build. It runs the finished program and checks its accesses to the heap. That is slow, but it also works when you cannot compile the program anew. On Ubuntu, `sudo apt install valgrind` brings it.

No tool sees everything. We tried both on the programs of this chapter:

| Mistake | plain run | `address` | `undefined` | valgrind |
|---|---|---|---|---|
| `split.c`, long word on the stack | late crash | found | found | not found |
| `neighbor.c`, inside a struct | wrong number | not found | found | not found |
| `late.c`, below | wrong text | found | not found | found |
| `twice.c`, below | crash | found | not found | found |

Valgrind's authors say themselves that it does not check the bounds of arrays, rows of fixed length such as `word`, on the stack [3]. AddressSanitizer guards the space around a variable, and the overflow in `neighbor.c` never leaves the struct. So use `address,undefined` together. And all of these tools only see what happens during the run: with a note of short words, they stay silent. The program is not proven correct by that. The test data must contain the long word.

**macOS:** The options are the same. The reports look a little different, and valgrind supports only older versions there, up to macOS 13 on computers with Intel processors [4].

**Windows:** `cl` knows `/fsanitize=address` [5], and valgrind does not run on Windows [4]. For this chapter it is easier to use a Linux inside Windows, the Windows Subsystem for Linux. In PowerShell with administrator rights, `wsl --install` sets it up [6], and in it the commands for Linux apply.

### Use after free

The program `late.c` stores a title, gives the memory back, and prints the title anyway:

```c {file=late.c}
    char *title = malloc(16);
    strcpy(title, "Terrace boards");
    free(title);

    char *code = malloc(16);
    strcpy(code, "bike lock 7391");
    printf("Title: %s\n", title);
    free(code);
```

`strcpy` copies a string into the place at the address. The last `printf` names `title` and nothing else. What does it print?

```console {os="Linux, macOS"}
$ cc late.c -o late
$ ./late
Title: bike lock 7391
```

The heap gave the free sixteen bytes to the next one who asked, which is its job. `title` still holds the old address, and there now lies the code of your bike lock. This is a **use after free**: the program uses memory that it has already given back. In the theater, this is somebody who has collected the coat and kept the tag. The hook has gone to the next guest, and the old tag now leads to a stranger's coat.

![Three states of stack and heap. First, title on the stack leads to the text Terrace boards on the heap. After free, title still leads there, but the place is free. After the second malloc, title and code lead to the same place, which holds bike lock 7391.](../images/stack-and-heap.svg)
*Figure: `free` changes nothing on the stack. The address in `title` stays, and from the second picture on it leads to a place that no longer belongs to it.*

The figure also shows why reading the source code is not enough. `free(title)` looks as if `title` were gone afterwards. With `cc -O2`, the same program printed a few unreadable characters here, because the compiler had left out work that a correct program would not miss. The tool names three lines, the use, the release and the origin:

```console {os="Linux, macOS"}
$ cc -g -fsanitize=address late.c -o late
$ ./late
==540==ERROR: AddressSanitizer: heap-use-after-free on address 0x7b567f3e0010 ...
READ of size 2 at 0x7b567f3e0010 thread T0
...
    #3 0x560ad90552f9 in main /home/you/aimee/late.c:13
...
freed by thread T0 here:
...
    #1 0x560ad905529f in main /home/you/aimee/late.c:9
...
```

Now the same steps in Rust. `drop` gives a value back early, like `free`:

```rust {file=late.rs}
    let title = String::from("Terrace boards");
    drop(title);

    let code = String::from("bike lock 7391");
    println!("Title: {title}");
    drop(code);
```

```console {os=all}
$ rustc --edition 2024 late.rs
error[E0382]: borrow of moved value: `title`
 --> late.rs:7:23
  |
3 |     let title = String::from("Terrace boards");
  |         ----- move occurs because `title` has type `String`, which does not implement the `Copy` trait
4 |     drop(title);
  |          ----- value moved here
...
7 |     println!("Title: {title}");
  |                       ^^^^^ value borrowed here after move
...
```

There is no program that could print the wrong text. Compare the two reports: they name the same places, release and use. The difference is *when* you get them. AddressSanitizer needed a run that went past the mistake. The compiler read the text. What "moved" means comes in [the next section](#ownership-rusts-answer).

### Double free

A function shows a title and clears up behind itself. The caller does not know that, and clears up as well:

```c {file=twice.c}
void show(char *title) {
    printf("Title: %s\n", title);
    free(title);
}

int main(void) {
    char *title = malloc(16);
    strcpy(title, "Terrace boards");
    show(title);
    free(title);
}
```

Each of the two functions looks tidy by itself. Together they make a *double free*, the release of the same memory twice:

```console {os=Linux}
$ cc twice.c -o twice
$ ./twice
Title: Terrace boards
free(): double free detected in tcache 2
Aborted
```

The heap keeps a list of its free pieces. If the same piece is entered twice, it may later be given to two owners, who then overwrite each other's data. The manual calls the result undefined [7]. Here the C library of Ubuntu noticed it, because the two calls came directly one after the other. You cannot rely on that.

The real fault is that nobody wrote down who has to clear up. In C this belongs in a comment above the function, and nobody checks comments. In Rust it is part of the first line:

```rust {file=twice.rs}
fn show(title: String) {
    println!("Title: {title}");
}

fn main() {
    let title = String::from("Terrace boards");
    show(title);
    drop(title);
}
```

```console {os=all}
$ rustc --edition 2024 twice.rs
error[E0382]: use of moved value: `title`
 --> twice.rs:9:10
  |
7 |     let title = String::from("Terrace boards");
  |         ----- move occurs because `title` has type `String`, which does not implement the `Copy` trait
8 |     show(title);
  |          ----- value moved here
9 |     drop(title);
  |          ^^^^^ value used here after move
  |
note: consider changing this parameter type in function `show` to borrow instead if owning the value isn't necessary
...
```

The parameter `title: String` says that `show` takes the title over. After the call, the caller has nothing left to give back. The compiler even suggests the better design: `show` should only borrow.

### Why this is more than a crash

All three mistakes make a program read or change data that it was never meant to touch. If the input comes from a stranger, the stranger has a say in what is overwritten. That is why such faults count among the serious security holes, and why updates for browsers and operating systems so often mention them. The chapter ["Understanding Common Attacks"](https://github.com/rbe/security-book/blob/main/chapters/common-attacks/content/common-attacks.md) of the Security Book looks at the buffer overflow from that side.

Why does C allow it at all? Dennis Ritchie made the language in the early 1970s at Bell Labs, step by step out of a smaller one called B, in order to write the operating system Unix with it. B came from a computer with 8K words of memory. On such a machine, a language has to stay close to the hardware, and a check before each access is a luxury. Ritchie later called C "quirky, flawed, and an enormous success" [8]. The success is the reason why the flaw concerns us to this day.

For your own programs, the rule is simple: whatever comes from outside may be longer than you think. Check the length before you copy, or use a language that does it.

> **Remember:** A C program with a memory error can run, print the right answer and pass its tests. Build it with `-g -fsanitize=address,undefined` while you develop, and feed it the longest, the shortest and the strangest input you can think of.

## Ownership: Rust's answer

Rust has neither a `free` that you must not forget nor somebody who clears up behind you while the program runs. It has **ownership**, a set of rules that the compiler checks [9]:

1. Every value has an owner, a variable.
2. There is only one owner at a time.
3. When the owner goes out of scope, the value is dropped, and its memory is given back.

The third rule replaces `free`. The scope ends at a curly bracket, and there the compiler puts in the release for you. The second rule makes sure that this happens only once. If two variables owned the same text, both would clear it up at their brackets.

So what is `let order = drinks;` in Rust? Two owners are forbidden, so the ownership *moves*: `order` has the list, and `drinks` is no longer valid. If you use it all the same, you get `borrow of moved value`, the message from above. Handing a value to a function is the same step, so `show(title)` moved the title into `show`, where it was dropped at the closing bracket. Returning a value moves it to the caller.

One line, three languages, and three meanings:

| | What `order = drinks` does with a list | Afterwards |
|---|---|---|
| Python | copies the reference | two names, one list |
| Go | copies address and length | two names, the same contents, until one of them moves |
| Rust | moves the ownership | one name, one list |

If you do want two lists, say so with `drinks.clone()`. It copies everything, and you can see in the source code that it costs something. Simple values of fixed size such as numbers are just copied, as everywhere else. In the words of the message, `i32` implements `Copy`, and `String` does not.

> **Tip:** When a message about a moved value annoys you, `clone()` nearly always silences it, and an AI likes to reach for it. For a start, that is fine: the program is correct and only a little slower. Read such a `clone` as a question to yourself: who should own this?

## Borrowing and lifetimes

If every call took the value away, you would have to return it each time. For looking at something, you do not need to own it. **Borrowing** means handing over a reference while the owner stays the owner. There are two kinds, and `borrow.rs` has both:

```rust {file=borrow.rs}
fn count(drinks: &Vec<String>) -> usize {
    drinks.len()
}

fn add_milk(drinks: &mut Vec<String>) {
    drinks.push(String::from("milk"));
}

fn main() {
    let mut drinks = vec![String::from("tea")];
    add_milk(&mut drinks);
    println!("{} drinks: {drinks:?}", count(&drinks));
}
```

`&` borrows for reading, `&mut` for changing. This is what the `&` meant in the first lines of the Rust functions in chapters @functions-and-lists and @files-and-errors. The `*` there is the one from C: go to the place and use what lies there. The program prints `2 drinks: ["tea", "milk"]`. In Python, you had to know whether a function changes your list. Here you can see it at the call: `&mut` may change it, `&` may not.

One rule governs all borrowing: at any time there is either one reference for changing or any number for reading [10]. That sounds like red tape. The next pair shows what it is good for.

### A list that moves house

A C program remembers where the first price is, and then lets the list grow. `realloc` makes a piece of the heap larger. If there is no room behind it, the contents move to another place, and the old one becomes free:

```c {file=grow.c}
    int *first = &prices[0];
    prices = realloc(prices, 1000 * sizeof(int));
    printf("First price: %d\n", *first);
```

```console {os="Linux, macOS"}
$ cc grow.c -o grow
$ ./grow
First price: 35
$ cc -g -fsanitize=address grow.c -o grow
$ ./grow
==554==ERROR: AddressSanitizer: heap-use-after-free on address 0x7b5f46be0010 ...
...
```

The plain run gives the right answer. There happened to be room behind the list, so it did not move. On a busier day it would, and `first` would lead to nowhere. It is a use after free in which no line says `free`, and it is easy to miss in a review.

In Rust, `push` lets a list grow, and it may have to move as well:

```rust {file=grow.rs}
    let first = &prices[0];
    prices.push(19);
    println!("First price: {first}");
```

```console {os=all}
$ rustc --edition 2024 grow.rs
error[E0502]: cannot borrow `prices` as mutable because it is also borrowed as immutable
 --> grow.rs:6:5
  |
5 |     let first = &prices[0];
  |                  ------ immutable borrow occurs here
6 |     prices.push(19);
  |     ^^^^^^^^^^^^^^^ mutable borrow occurs here
7 |     println!("First price: {first}");
  |                             ----- immutable borrow later used here
...
```

*Mutable* means changeable. While `first` is still needed, nobody may change the list. Swap the last two lines, and it compiles, because the loan ends with its last use.

### How long a reference is valid

The **lifetime** of a reference is the stretch of the program in which it may be used. It must not be longer than the life of the value it leads to. This C function breaks that rule:

```c {file=gone.c}
int *best_price(void) {
    int best = 19;
    int *where = &best;
    return where;
}
```

`best` lies on the stack, in the block of `best_price`. When the function returns, the block is taken off, and the caller holds an address in a place that the next call will use. Built with plain `cc`, our program still printed `Best price: 19`, without any warning. With `cc -O2` it printed `Best price: 0`, and only then did the compiler warn that the function `returns address of local variable`. In Rust, the same function looks like this:

```rust {file=gone.rs}
fn best_price() -> &i32 {
    let best = 19;
    &best
}
```

```console {os=all}
$ rustc --edition 2024 gone.rs
error[E0106]: missing lifetime specifier
 --> gone.rs:2:20
  |
2 | fn best_price() -> &i32 {
  |                    ^ expected named lifetime parameter
  |
  = help: this function's return type contains a borrowed value, but there is no value for it to be borrowed from
...
```

The help line says it well: a borrowed value has to be borrowed from somebody. The repair is to return the number itself, `-> i32`.

A function that takes a reference and returns one is another matter. This one returns the first word of a text, without copying it:

```rust {file=first_word.rs}
fn first_word(text: &str) -> &str {
    text.split_whitespace().next().unwrap_or("")
}
```

There is only one reference going in, so the one coming out must be borrowed from it. The compiler concludes this by itself, and then watches the caller. Here the note lives only inside the inner brackets:

```rust {file=first_word.rs}
    let first;
    {
        let note = String::from("Terrace boards");
        first = first_word(&note);
    }
    println!("{first}");
```

The answer is `` `note` does not live long enough ``, with an arrow to the bracket at which it is dropped "while still borrowed". If a function takes *two* references, the compiler cannot guess from which one the result comes. Then you write it down with a name for the lifetime, `'a`:

```rust
fn longer<'a>(a: &'a str, b: &'a str) -> &'a str {
```

Read it as: the result is valid only as long as both `a` and `b` are. The name makes nothing live longer. It tells the compiler what to check. For the programs in this part of the book, you will rarely have to write one.

### The splitter in Rust

Now you can read Bruno's successor completely. First the part that makes a word out of a piece of text:

```rust {file=splitter/split.rs}
fn normalize(part: &str) -> String {
    let word = part.trim_matches(|c: char| !c.is_alphanumeric());
    word.to_lowercase().replace('ß', "ss")
}
```

It borrows `part` and returns a `String` that belongs to the caller. `trim_matches` cuts off everything at both ends that is neither a letter nor a digit. The piece between the bars is a small function without a name: it gets a character `c` and says whether to cut it. `word` is again only a reference into `part`, so nothing is copied until `to_lowercase` makes a new text.

```rust {file=splitter/split.rs}
fn main() -> io::Result<()> {
    let text = io::read_to_string(io::stdin())?;
    for part in text.split_whitespace() {
        let word = normalize(part);
        if !word.is_empty() {
            println!("{word}");
        }
    }
    Ok(())
}
```

`text` owns all of the input. Every `part` is borrowed from it. Every `word` is dropped at the end of its round. There is no 16 in the program, no `free`, and no length that somebody has to count.

```console {os="Linux, macOS"}
$ cd splitter
$ rustc --edition 2024 split.rs
$ ./split < ../new.txt
pay
the
kraftfahrzeughaftpflichtversicherung
by
friday
$ cd ..
```

Does it find the same words as Aimee's `text.py`? The small program `words.py` prints those, one per line. Send the whole collection through both, and let `diff` compare the results. It prints the lines that differ:

```console {os="Linux, macOS"}
$ cat collection/*.txt collection/*.md > all.txt
$ splitter/split < all.txt > rust.txt
$ python3 words.py < all.txt > python.txt
$ diff rust.txt python.txt
```

No output: all 747 words are the same. The counter-check is a text that must differ. In chapter @numbers-and-text, you met letters whose accent is stored as a separate character. `normalize` in Python joins the two. Rust's standard library has no function for that, so our version cuts such an accent off at the end of a word:

```console {os="Linux, macOS"}
$ python3 -c 'print("cafe\u0301")' > accent.txt
$ splitter/split < accent.txt
cafe
$ python3 words.py < accent.txt
café
```

The compiler had nothing to say about this. It checks who owns the memory. Whether the words are right is still your question. So Aimee goes on working with `text.py`, and the splitter waits in its folder. In part II, in chapter @faster, it gets a library for the accents and takes over the work.

## Garbage collection: Python and Go

Python and Go give the task to somebody else. With **garbage collection**, a part of the running program finds the values that can no longer be reached and gives their memory back. "Reached" is meant literally: start at the variables that exist now, follow every reference, and from there every further one. What you do not come across, no line of the program can ever use again.

So a use after free cannot happen. As long as you hold a tag, the coat stays. A double free cannot happen either, because you never free anything. In Go, even the function with the local variable is correct:

```go {file=gone.go}
func bestPrice() *int {
	best := 19
	return &best
}
```

`go run gone.go` prints `Best price: 19`, and here you may rely on it. The compiler sees that the address leaves the function and puts `best` on the heap [11]. Ask it with `go build -gcflags=-m gone.go`, and among other things it reports `moved to heap: best`.

### Python counts

The usual Python has a counter in every value: how many references lead here? At zero, the value is cleared away at once [12]. You can watch it. `weakref.finalize` calls a function when a value goes. It does not work with a plain list, but it does with a `Counter`. `del` removes a name:

```python
>>> import gc, weakref
>>> from collections import Counter
>>> drinks = Counter(["tea", "water"])
>>> alarm = weakref.finalize(drinks, print, "cleared away")
>>> order = drinks
>>> del drinks
>>> del order
cleared away
```

`del drinks` did nothing to the value, because `order` still led to it. Only the last name mattered. Now let the value contain a reference to itself. Predict what `del` does this time:

```python
>>> drinks = Counter(["tea", "water"])
>>> alarm = weakref.finalize(drinks, print, "cleared away")
>>> drinks["myself"] = drinks
>>> del drinks
>>> gc.collect()
cleared away
2
```

After `del`, nobody can reach the value, but its counter stands at 1, thanks to itself. For such circles Python has a second collector, which follows the references. It starts by itself from time to time, and `gc.collect()` starts it now. (The last line is the number of things it found.) Do not build anything on the exact moment. Python's manual says so expressly and advises closing files yourself [12], which is what `with` does.

### Go searches

Go does not count. Its collector follows the references from time to time while the program is running, marks everything it reaches, and gives the rest back [13]. The program `forget.go` makes a list of about 100 megabytes and keeps it under two names, a variable and an entry in a map. The function `report` starts the collector and prints how much of the heap is in use:

```go {file=forget.go}
	report("at the start: ")
	list := make([]int64, 12_500_000)
	index := map[string][]int64{"terrace": list}
	report("list is made: ")
	list = nil
	report("list is nil:  ")
	delete(index, "terrace")
	report("entry deleted:")
```

```console {os=all}
$ go run forget.go
at the start:  0 MB
list is made:  100 MB
list is nil:   100 MB
entry deleted: 0 MB
```

Look at the third line. The program no longer needs the list, but the map still leads to it, and the collector cannot know your plans. This is how a program with garbage collection leaks: a map or a list that only ever grows. A service that remembers every question it was asked will one day be stopped by the operating system, in Go as in Python.

## Three strategies, three prices

| | By hand: C | Garbage collection: Python, Go | Ownership: Rust |
|---|---|---|---|
| Who gives memory back? | you | a part of the running program | the compiler puts it in |
| When? | when you say so | some time after the last use, in Python mostly at once | at the end of the scope |
| Use after free, double free | possible | not possible in ordinary code | rejected by the compiler |
| Index beyond the end | silent damage | stops with an error | stops with an error |
| Memory leak | easily, a forgotten `free` | if something still leads to it | rare, but possible |
| You pay with | your attention, forever | time and memory during the run | time while learning and writing |

The last row explains why all three exist. An elevator controller with a few kilobytes has no room for a collector. A script that runs for two seconds is not worth a discussion with a strict compiler. How much a collector costs depends on how much the program keeps and how often it makes new values. For Go, you can even choose: more memory for less work, or the other way round [13].

In old and large programs, people do not switch everything over. Google writes more and more of the new code for Android in Rust, beside the existing C and C++. In 2025, memory errors made up less than 20 percent of the security holes in Android for the first time, and in the Rust code the company counted about a thousand times fewer of them per line [14]. These are the company's own figures about its own product.

### What Rust does not prevent

- **Wrong results.** The accent in `café` is an example.
- **A stop while it runs.** An index beyond the end ends the program. That is better than damage, but the user is still left without an answer.
- **An integer overflow** in a program built with `-O`. It wraps around, as you saw in chapter @numbers-and-text.
- **A memory leak.** Two values that share ownership and lead to each other are never dropped. The Rust book says openly that preventing leaks is not among the guarantees [15].
- **Mistakes in `unsafe`.**

The last point needs a look. Some things the compiler cannot check, such as talking to hardware or calling a function in C. For these there is a block that begins with `unsafe`. It allows a few additional actions, above all following a *raw pointer*, an address without owner or lifetime, as in C. All other checks stay on [16]. This is the loop of `neighbor.rs` again, written with such a pointer:

```rust {file=trust.rs}
    let start = entry.word.as_mut_ptr();
    let mut i = 0;
    for letter in word.bytes() {
        unsafe { *start.add(i) = letter }
        i += 1;
    }
```

```console {os="Linux, macOS"}
$ rustc --edition 2024 trust.rs
$ ./trust electrocardiogram
electrocardiogram: 109 times
```

There is our old friend, 109. The word `unsafe` means "I have checked this myself", and here nobody had. Its use is that you can search for it. In a C program, every line can be the one with the memory error. In a Rust program, you begin with the `unsafe` blocks. When an assistant offers you one to get rid of a compiler message, decline. The programs in this part of the book need none.

## Exercise: draw it, break it, let the compiler read it

Three small C programs, each with one of the three mistakes. Copy `puzzle_a.c`, `puzzle_b.c` and `puzzle_c.c` from the folder `memory` of the repository. For part C and part D, copy `start_a.rs`, `start_b.rs`, `start_c.rs` and `splitter/split_start.c` as well. The files `puzzle_a.rs` to `puzzle_c.rs` are solutions, so do not open them yet.

### Part A: draw first (15 minutes)

Read each program, and draw the memory with pencil and paper: the stack on the left, the heap on the right, an arrow for each pointer. Draw one picture for the moment just before the mistake. Then write down which of the three mistakes it is, in which line, and what you expect to see.

### Part B: run it, plain and with a tool (15 minutes)

1. Build each program with plain `cc`, and run it twice. Does it crash? Is the result wrong? Is it the same both times?
2. Build it again with `-g -fsanitize=address,undefined`, and run it. Find three things in the report: the kind of mistake, your line, and for the heap the line in which the memory was released.
3. Correct your drawing if the report disagrees with it.

### Part C: the same mistake in Rust (35 minutes)

The three start files have `main` and the data already, and they can be built as they are. The comment in each says where your lines go. Put the mistake of the C program there, no more. This is all the Rust you need:

| In C | In Rust |
|---|---|
| `for (int i = 0; i < 3; i++) {` | `for i in 0..3 {` |
| `for (int i = 0; i <= 3; i++) {` | `for i in 0..=3 {` |
| `sum = sum + prices[i];` | `sum += prices[i];` |
| `int *offer = prices;` | `let mut offer = prices;` |
| `offer[1] = 200;` | `offer[1] = 200;` |
| `free(prices);` | `drop(prices);`, or the end of the scope |
| `printf("Price: %d\n", prices[0]);` | `println!("Price: {}", prices[0]);` |

1. Predict for each one: does the compiler refuse it, does it stop while running, or does it go through?
2. Add your lines, build it with `rustc --edition 2024 start_a.rs`, and so on. Read each message to the end, and write down the sentence that corresponds to your arrow in the drawing.
3. In `start_c.rs`, `total` contains no `drop`. Where is the list given back?

### Part D: repair Bruno's splitter (45 minutes)

In `split_start.c`, the word already lies on the heap, in a piece of `size` bytes. The function `resize(word, size)` is there too. It asks `realloc` for a larger piece and returns its address, because the piece may have moved. What is missing is the decision, at the two comments that begin with "Your line".

1. Build it with `-g -fsanitize=address,undefined`, and give it words of 15 and 16 letters. What does the report say?
2. When exactly is the word full? Think of the zero at the end. Write the condition on paper, and try it with the lengths 15 and 16.
3. Write the condition. When it is true, double `size` and call `resize`. Mind where the new address has to go.
4. Who gives the memory back, and when?

<details>
<summary>Hints for the solution</summary>

**Puzzle A** is a buffer overflow, in reading this time. The array has the places 0, 1 and 2, and the loop goes to 3 because of `<=`. With plain `cc`, we saw another nonsensical sum at every start, and no crash. The report says `stack-buffer-overflow`, `puzzle_a.c:8`. Rust builds the program, and it stops with `index out of bounds: the len is 3 but the index is 3`. If you write `for price in prices`, there is no index that could be wrong.

**Puzzle B** is a double free. `offer = prices` copies the address, so your drawing has two arrows and one box. Changing the offer changes the price too, and it prints `Second price: 200`. Line 13 frees the box a second time. In Rust, `let mut offer = prices;` moves the list, and the first use of `prices` afterwards is refused with `borrow of moved value`.

**Puzzle C** is a use after free. `total` calculates and also clears up, which its name does not say. The total is right, and the first price afterwards is garbage. The report names line 16 for the use and line 7 for the release. In Rust, the parameter `prices: Vec<i32>` takes the list over, and the compiler suggests borrowing. With `&Vec<i32>` in the function and `total(&prices)` in the call, the program is correct.

In `start_c.rs`, `total` owns the list, so the list is dropped at the closing bracket of `total`.

**Part D.** The function that was given also deals with a refusal:

```c {file=splitter/split_fixed.c}
char *resize(char *word, int size) {
    char *bigger = realloc(word, size);
    if (bigger == NULL) {
        fputs("No memory left.\n", stderr);
        exit(1);
    }
    return bigger;
}
```

`NULL` is the address that leads nowhere, C's way of saying "nothing". `realloc(NULL, size)` works like `malloc(size)`, so the first piece comes from the same function. In the loop, the question comes before the writing:

```c {file=splitter/split_fixed.c}
            // One place must stay free for the zero at the end.
            if (length == size - 1) {
                size = size * 2;
                word = resize(word, size);
            }
            word[length] = tolower(c);
            length++;
```

At the end stands `free(word);`. Whoever writes `length == size` has a program that is wrong only for words of exactly 16, 32, 64 letters.

</details>

### How to check your solution

- For each puzzle, the kind of mistake in the report is the one below your drawing.
- Your Rust versions of B and C do not compile. Counter-check: repair each with one change, by borrowing or with `clone()`, and it prints the right numbers.
- All three start files are built without your lines, so a refusal comes from what you added.
- The repaired splitter, built with `-g -fsanitize=address,undefined`, handles `new.txt` and words of 15, 16, 17, 31, 32 and 33 letters without a report. The same words give a report with the old `split.c`, except the one with 15.
- `./split-c < ../all.txt` and your version print the same for the whole collection. Compare them with `diff`.

## Summary

- Memory is a row of numbered bytes. A pointer is a variable that holds such a number.
- Variables of a function lie on the call stack and disappear with it. The heap is for what lives longer or has no fixed size, and somebody has to clear it up.
- Assigning a list copies the reference in Python and the small part with the address in Go. In Rust it moves the ownership.
- In C, a write beyond the end, a use after free and a double free are undefined behavior. A crash is the good case, a wrong value somewhere else is the usual one.
- The sanitizers and valgrind find such errors when they happen during a run. Rust's compiler finds the last two without a run, and turns the first into a clean stop.
- Garbage collection prevents both freeing mistakes at the price of time and memory. No strategy prevents every leak, and none prevents a wrong result.

Ask of any code, your own or an AI's: how large can this get, and who gives it back? In C you have to answer that yourself for every line. In Rust the compiler asks.

Bruno took it like a professional. "Thirty-six letters", he said, and counted again. "An elevator would never have said that."

### Review questions

1. `split.c` prints all words correctly and is stopped only at the end. Why so late?
2. A test with fifty notes finds no error in a C program, not even with AddressSanitizer. What do you know, and what do you not know?
3. After `free(title)`, what is stored in `title`?
4. In Python, a function appends to its parameter, and the list of the caller grows. In Rust, how can you see at the call whether that may happen?
5. A Go program needs a little more memory every day. Go has garbage collection. How is that possible?
6. An AI repairs a message about a moved value with `clone()`, and another one with `unsafe`. Which change do you accept more easily, and why?

<details>
<summary>Answers</summary>

1. Writing beyond the end is not checked. The guard value behind the buffer is compared only when the function ends, here at the end of `main`.
2. That none of the accesses in this run was detected as wrong. You do not know what happens with other input, such as a longer word, and AddressSanitizer does not see an overflow inside a struct.
3. The same address as before. `free` gives back the memory behind it and does not change the pointer.
4. By `&mut`. With `&`, the function can only read. Without either, it takes the list over.
5. Something still leads to the old values, for example a map that only grows. The collector clears up only what cannot be reached.
6. `clone()`. It costs time and memory, but the compiler goes on checking everything. With `unsafe`, it takes the author's word for it.

</details>

### New terms

computer memory, address, pointer, reference, call stack, heap, buffer overflow, use after free, memory leak, manual memory management, ownership, borrowing, lifetime, garbage collection. Short explanations are in the glossary (chapter @glossary).

### What comes next

You now know that a list is an address, a length, and a row of values on the heap. That row is quick to walk along, but to find a word in it, Aimee has to walk along all of it, for every search, through every note. Forty notes forgive that. Chapter @data-structures asks how the same values can be arranged so that the program hardly has to search at all.

## Sources {-}

1. GCC documentation, "Program Instrumentation Options", <https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html>
2. Clang documentation, "AddressSanitizer", <https://clang.llvm.org/docs/AddressSanitizer.html>
3. Valgrind, "Frequently Asked Questions", <https://valgrind.org/docs/manual/faq.html>
4. Valgrind, "Supported Platforms", <https://valgrind.org/info/platforms.html>
5. Microsoft, C++ documentation, "/fsanitize (Enable sanitizers)", <https://learn.microsoft.com/en-us/cpp/build/reference/fsanitize>
6. Microsoft, "How to install Linux on Windows with WSL", <https://learn.microsoft.com/windows/wsl/install>
7. Linux manual page malloc(3), <https://man7.org/linux/man-pages/man3/malloc.3.html>
8. Dennis M. Ritchie: "The Development of the C Language", 1993, <https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html>
9. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "What Is Ownership?", <https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html>
10. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "References and Borrowing", <https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html>
11. Go documentation, "Frequently Asked Questions", "How do I know whether a variable is allocated on the heap or the stack?", <https://go.dev/doc/faq#stack_or_heap>
12. Python documentation, "Data model", section "Objects, values and types", <https://docs.python.org/3/reference/datamodel.html>
13. Go documentation, "A Guide to the Go Garbage Collector", <https://go.dev/doc/gc-guide>
14. Jeff Vander Stoep: "Rust in Android: move fast and fix things", Google, 13 November 2025, <https://blog.google/security/rust-in-android-move-fast-fix-things/>
15. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Reference Cycles Can Leak Memory", <https://doc.rust-lang.org/book/ch15-06-reference-cycles.html>
16. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Unsafe Rust", <https://doc.rust-lang.org/book/ch20-01-unsafe-rust.html>

Bruno, his splitter and the notes are invented.
