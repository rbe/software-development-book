# Guest: Lisp, Scheme and Racket

**Learning goal:** After this chapter you can read a small Racket program, extend the language with a macro and say what other languages took from Lisp.

**Prerequisites:** chapters @styles and @query-language, and your folder `aimee` with the folder `collection` in it. You install Racket at the start. Rust and Python are needed for one comparison each.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Racket 8.18, Rust 1.93.1 and Python 3.14.4. On 1 January 2027, the programs also passed their tests on macOS and Windows. The hints for installing it there come from Racket's download page. State: December 2026.

## The Lisp family since 1958

A Thursday in January, the back room of a bicycle workshop. Five programmers meet here regularly, and today each draws a piece of paper from a helmet. On it is a language that nobody at the table uses for work. In December, each of them has to tell the others one thing that this language made them see.

You unfold your paper. It says "Racket". Somebody finds an example on a phone and passes it around:

```racket
(if (> guests chairs) "stand" "sit")
```

"Looks like somebody spilled a box of parentheses", says your neighbor. You have eleven months.

This is the language of the year from chapter @first-program, and here the book begins to follow its own advice. Racket is the first guest, and Aimee stays as it is. The guest shows one idea more clearly than Python or Go can, and you take that idea home.

Racket stands in a long line. John McCarthy began to build Lisp at MIT in the fall of 1958, for work on artificial intelligence. It was to calculate with symbols and lists, where other languages calculated with numbers [1]. Some relatives:

| Language | Since | What it is known for |
|---|---|---|
| Lisp | 1958 | programs that are written as lists [1] |
| Scheme | 1975 | a small Lisp by Gerald Jay Sussman and Guy L. Steele, in which functions remember where they were made [2] |
| Common Lisp | work began in 1981 | the attempt to unite a family that had split into many dialects [3] |
| Racket | 1995, under this name since 2010 | began as a project for teaching beginners, by Matthias Felleisen and others; now a language for making languages [4] |
| Clojure | 2007 | a Lisp by Rich Hickey on the platform of Java, with data that does not change [5][6] |

Until 2010, Racket was called PLT Scheme. The name was changed because the word "Scheme" in it had become misleading [7].

### Install it

**Linux:** On Ubuntu, one package is enough. It takes about 500 MB:

```console {os=Linux}
$ sudo apt install --no-install-recommends racket
```

**macOS:** There is an installer on download.racket-lang.org, with a checksum for each file [8]. The link leads to version 8.18, the one that Ubuntu has and that we tested. If the terminal does not find `racket` afterwards, use DrRacket, the editor that comes with it.

**Windows:** The same page has an installer for Windows, also with DrRacket [8].

Make a folder beside `aimee`, so that the two do not get mixed up. You are in `aimee`:

```console {os=all}
$ cd ..
$ mkdir racket
$ cd racket
```

## S-expressions: the parentheses are the tree

Start `racket` without a file. It shows a `>` and waits. Type what stands after the `>`, and predict each answer:

```console {os=all}
$ racket
Welcome to Racket v8.18 [cs].
> (+ 1 2)
3
> (* (+ 1 2) 10)
30
> (if (> 3 2) "yes" "no")
"yes"
```

That is nearly the whole grammar. An opening parenthesis, then what is to be done, then what it is done with, then the closing parenthesis. A function is called like this, and `+` is a function like any other. `if` has the same form, with a condition and two values.

Such an expression is called an **S-expression**, short for "symbolic expression". It is either a single thing, such as `3` or `terrace`, or a pair of parentheses with S-expressions inside.

There is no rule that multiplication comes before addition, because the question never comes up. You always write down what belongs together. In chapter @query-language, that was exactly the work of your parser. It read `terrace and not winter since:2026-05`, found out what belongs to what, and built a tree. The method `String` then printed the tree in one line:

```text
((terrace and (not winter)) and since:2026-05)
```

Your Go program has printed an S-expression. If that is true, Racket must be able to read it, without a lexer or parser from you. `read` takes a text and returns the expression in it:

```racket
> (define tree
    (read (open-input-string "((terrace and (not winter)) and since:2026-05)")))
> (length tree)
3
> (first tree)
'(terrace and (not winter))
> (second tree)
'and
```

`define` gives a value a name, and `open-input-string` lets a text be read like a file. The result is a list with three entries. The first is a list again, and in it is another one. **Lists in lists are a tree.** In Go, it took 88 lines of lexer and 116 lines of parser to get there.

Lisp only has another habit about the order: what is to be done stands in front. So the same query looks like this in Racket:

```racket
(and (and terrace (not winter)) (since 2026-05))
```

![On the left the tree of the query with numbered nodes: 1 is the "and" at the top, 2 the "and" below it, 3 the "not", 4 "since". On the right the same query in Racket, each pair of parentheses drawn as a box with the number of its node, and the boxes lie inside each other in the same way.](../images/code-as-data.svg)
*Figure: Each pair of parentheses on the right is one node on the left. Whoever writes Racket types the tree directly.*

Go kept a filter and its date in one node. Here, `since` is a small list of its own.

Now the parentheses have an explanation. Other languages have a syntax that is comfortable for people, and a parser turns it into a tree. In Lisp, people do the work of the parser. What they get for it is the subject of the sections on [data](#code-as-data) and [macros](#macros-extend-the-language).

> **Tip:** Lisp programmers do not count parentheses. An editor that shows the partner of each one does it for them, and the indentation shows the structure. All closing ones stand together at the end of the last line.

## The REPL: try it in conversation

What you have just used is a **REPL**, short for *read, eval, print, loop*. It reads an expression, evaluates it, prints the result, and starts again. Python's `>>>` is one too.

Mistakes are cheap here. Make two:

```racket
> (3)
; application: not a procedure;
;  expected a procedure that can be applied to arguments
;   given: 3
> terrace
; terrace: undefined;
;  cannot reference an identifier before its definition
;   in module: top-level
```

The first one happens to everybody who comes from another language. Parentheses never just group in Racket. They mean "do this", and 3 cannot be done. (*Procedure* is Racket's word for function.) The second you know from Python as `NameError`.

End the conversation with `(exit)`. What should last belongs in a file. A file begins with `#lang racket`, the language it is written in, and `;` starts a comment.

## Closures: functions that remember

Save this as `counter.rkt`:

```racket {file=counter.rkt}
#lang racket
(provide make-counter)

; Each call returns a new function with a number of its own.
(define (make-counter)
  (define count 0)
  (lambda ()
    (set! count (+ count 1))
    count))
```

`(define (make-counter) ...)` defines a function, here without parameters. `provide` allows other files to use it. `lambda` makes a function without a name, as in Python, and the last expression is the return value. `set!` changes a variable. The exclamation mark is a warning that something changes.

So `make-counter` returns a function. But `count` is a local variable of `make-counter`. When the call is over, it should be gone, as chapter @memory showed with the call stack. Start `racket` again in this folder and predict the three numbers:

```racket
> (require "counter.rkt")
> (define mugs (make-counter))
> (define plates (make-counter))
> (mugs)
1
> (mugs)
2
> (plates)
1
```

`count` is still there, and there are two of them. A **closure** is a function together with the variables that were around it when it was made. `mugs` carries its own `count` along, `plates` another one, and nobody else can reach them. As long as the function lives, its variables live too. Chapter @styles would call that encapsulation: a closure is close to an object with one private field and one method.

Closures of this kind are a gift of Scheme to the family [3]. In December 1975, Sussman and Steele described Scheme, in which every `lambda` is closed in the surroundings where it stands [2]. They were trying to understand another theory, the "actors" of Carl Hewitt, and wrote a tiny Lisp for it. One loop of their language is not built in at all: it is translated into functions that call themselves. Scheme kept this taste for few and general parts. Its later reports say that features should not be piled on top of each other, and that a small number of rules is enough for a practical language [9].

Python, Go and Rust all have closures today. Go's manual even uses the word [10].

### Recursion that does not run out

A loop that is a function calling itself: would that not fill the call stack? In Python, it does, as you saw in chapter @functions-and-lists. `tail.py` counts down from a million by calling itself:

```python {file=tail.py}
def down(n):
    if n == 0:
        return "done"
    return down(n - 1)


print(down(1_000_000))
```

```console {os=all}
$ python3 tail.py
...
RecursionError: maximum recursion depth exceeded
```

After a thousand calls or so, Python stops, before the stack from chapter @memory overflows. Now the same in Racket, in `tail.rkt`:

```racket {file=tail.rkt}
#lang racket
(provide down total)

(define (down n)
  (if (= n 0)
      "done"
      (down (- n 1))))

(define (total n)
  (if (= n 0)
      0
      (+ n (total (- n 1)))))
```

```racket
> (require "tail.rkt")
> (down 1000000)
"done"
```

Look at what is left to do when `(down (- n 1))` returns: nothing, its answer is the answer. A call in this place is a **tail call**. The frame of the caller is no longer needed, so the new call can take its place, and the stack does not grow. Every implementation of Scheme must work this way [11], and Racket does too. That is why it can do without a built-in loop.

`total` in the same file ends with `(+ n (total (- n 1)))`. There, an addition is still waiting, so it is no tail call. For ten million numbers, the program with `down` used 136 MiB of memory on our machine and the one with `total` 334. Racket lets its stack grow, where Python sets a limit. In Python, Go and Rust you cannot rely on tail calls, so write a loop when the depth depends on the data. In return, a traceback in Python shows every call on the way, and a tail call leaves no trace.

## Code as data

In the output above, there was an apostrophe in front of the lists. It is a *quote*, and it says: leave this as it stands, do not evaluate it. Put one in front of a calculation:

```racket
> (define sum '(+ 3 4))
> sum
'(+ 3 4)
> (first sum)
'+
> (rest sum)
'(3 4)
> (eval sum)
7
```

`sum` is a list with three entries: the symbol `+`, a 3 and a 4. A *symbol* is a name used as a value. The same list is a program, because `eval` can run it. So a program can build another one from its pieces. `cons` puts something at the front of a list:

```racket
> (eval (cons '* (rest sum)))
12
```

A language in which programs are written in the form of its own ordinary data is called homoiconic, and the property is **homoiconicity**. The word was made for another language, and people disagree about what exactly it covers [12]. For daily use this is enough: what you type and the tree that a program sees are the same list.

Python shows the difference. It has syntax trees too and even lets you look at them. It can parse one of our queries, which happens to be a correct expression in Python:

```python
>>> import ast
>>> print(ast.dump(ast.parse("terrace and not winter", mode="eval").body))
BoolOp(op=And(), values=[Name(id='terrace', ctx=Load()), UnaryOp(op=Not(), operand=Name(id='winter', ctx=Load()))])
```

The tree is there, but it looks like nothing you have ever typed, and to work with it you must learn a second vocabulary [13].

McCarthy had not planned it that way. There was to be a more comfortable notation, close to Fortran, for writing programs. In a paper of 1960, McCarthy defined a function `eval` in Lisp itself, to show that it can evaluate any Lisp program: the universal machine from chapter @query-language again, only shorter [14]. Then Steve Russell noticed that this `eval` could serve as an interpreter, and wrote it for the real machine by hand. From then on there was a running language, and it understood lists. The comfortable notation was never finished, and those who came later preferred the lists [1].

### Aimee's query language, once more

If a query is a list, only the interpreter is left to write. This is the heart of `query.rkt`:

```racket {file=query.rkt}
(struct note (name date words))

(define (matches? tree note)
  (match tree
    [(list 'and left right) (and (matches? left note) (matches? right note))]
    [(list 'or left right) (or (matches? left note) (matches? right note))]
    [(list 'not inner) (not (matches? inner note))]
    [(list 'since date) (string>=? (note-date note) (symbol->string date))]
    [(list 'before date) (string<? (note-date note) (symbol->string date))]
    [(? symbol? word)
     (set-member? (note-words note) (string-foldcase (symbol->string word)))]))
```

`struct` makes a record, and `note-date` reads its field `date`. `match` compares the tree with patterns, as in Python and Rust. The first pattern means: a list of three, with the symbol `and` in front, and the other two get the names `left` and `right`. The last one fits every single symbol and looks for it among the words of the note. A question mark at the end of a name says that the function answers yes or no. Square brackets mean the same as round ones and only help the eye.

The rest of the file reads the notes. Copy it from the folder `racket` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). At its end is the part that runs when you start the file, like the lines below `if __name__ == "__main__":` in Python:

```racket {file=query.rkt}
(module+ main
  (match-define (vector folder query) (current-command-line-arguments))
  (define tree (read (open-input-string query)))
  (for ([note (read-notes folder)] #:when (matches? tree note))
    (displayln (note-name note))))
```

The second line of `main` is the lexer and the parser.

```console {os=all}
$ racket query.rkt ../aimee/collection "(and terrace (not winter))"
2026-05-23-terrace-boards.txt
2026-06-11-roof-cafe.txt
```

These are the same two notes that Aimee found. The file has 33 lines, and the package `query` in Go has about 350 without its tests. Now ask for something wrong:

```console {os=all}
$ racket query.rkt ../aimee/collection "(and terrace (xor winter river))"
match: no matching clause for '(xor winter river)
```

No line of the message says at which character the mistake is. A word such as `240` is refused too, because `read` makes a number of it. And your friends would have to type the parentheses. Much of the Go code is there for people who make mistakes and do not know what a tree is. So this version is a sketch: good for trying out an idea in an hour, and no replacement.

### Reading is harmless, evaluating is not

If queries are lists, and `eval` runs lists, why write `matches?` at all? Create a file and pretend that a stranger sent you a query:

```racket
> (display-to-file "x" "old.txt")
> (define letter (read (open-input-string "(delete-file \"old.txt\")")))
> letter
'(delete-file "old.txt")
> (file-exists? "old.txt")
#t
> (eval letter)
> (file-exists? "old.txt")
#f
```

`#t` and `#f` are true and false. After `read`, the letter was a list with a symbol and a string, and nothing had happened. `eval` carried it out. Our `matches?` knows five words, `delete-file` is not among them, and so it stops with an error.

> **Careful:** Never give foreign text to `eval`, in no language. Read it as data, and let a small interpreter of your own decide what it may mean.

The chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book asks who takes text for a command, and follows the question through databases, command lines and web pages. The answer of an AI model is foreign text as well.

## Macros: extend the language

When you look for a mistake, you print a value and what it belongs to. In Python: `print("total * 2 =", total * 2)`. Everything is typed twice. A function that saves you this cannot be written. When you call `show(total * 2)`, the function gets the result, say 14, and never learns where it came from.

In Lisp, code is a list, so somebody could take the list before it is evaluated. A **macro** is a rule that turns a piece of code into another piece of code before the program runs. Save this as `macros.rkt`:

```racket
#lang racket
(provide show)

(define-syntax-rule (show code)
  (begin
    (printf "~s = ~s\n" 'code code)
    code))
```

The second line of the rule is the pattern: wherever `(show ...)` stands, call what is in it `code`. Below it is the template, the code to put there instead. `begin` does one thing after the other. In `printf`, each `~s` is a place for a value, and `'code` with the quote is the code itself.

```racket
> (require "macros.rkt" "counter.rkt")
> (show (+ 1 2))
(+ 1 2) = 3
3
```

The last line is the value that `show` hands on, so you can put it around any part of a calculation without changing the result.

### The trap: code that runs twice

Is that so? Use it on a counter, and predict both numbers:

```racket
> (define mugs (make-counter))
> (show (mugs))
(mugs) = 1
2
```

It prints 1 and returns 2. Look at what became of your code. `expand-once` applies the macro one time, and `syntax->datum` turns the result into a plain list:

```racket
> (syntax->datum (expand-once '(show (mugs))))
'(begin (printf "~s = ~s\n" '(mugs) (mugs)) (mugs))
```

`(mugs)` stands there twice without a quote, so it runs twice. A macro copies code, and a function gets a value. Only code with a side effect shows the fault. The remedy is to calculate once and keep the value. `let` gives it a name for the lines inside:

```racket {file=macros.rkt}
; Print a piece of code and its value, and hand the value on.
(define-syntax-rule (show code)
  (let ([value code])
    (printf "~s = ~s\n" 'code value)
    value))
```

Start `racket` again, because the old conversation still has the old rule, and make a new counter. Now `(show (mugs))` prints 1 and returns 1.

### What functions cannot do

A second macro. It returns its first value, or the second one if the first is `#f`. Add it to the file, and add its name in `provide`:

```racket {file=macros.rkt}
; The first value, or the second one if the first is #f.
(define-syntax-rule (either first second)
  (let ([found first])
    (if found found second)))
```

Compare it with a function that seems to do the same:

```racket
> (require "macros.rkt" "counter.rkt")
> (define (either-function first second) (if first first second))
> (either-function "roof" (show (+ 1 2)))
(+ 1 2) = 3
"roof"
> (either "roof" (show (+ 1 2)))
"roof"
```

The function's inputs are all worked out before the call. The macro decides what is worked out at all. That is why `or` and `if` can never be functions, and in Lisp you can make more of their kind yourself.

One danger remains. The template uses the name `found`. What if your own code has a variable of that name?

```racket
> (define found "roof")
> (either #f found)
"roof"
> (let ([found #f]) (if found found found))
#f
```

The last expression is what you get if you put the pieces in by hand. There, your `found` is hidden by the one from the template, and the answer is wrong. The macro gives the right answer, because Racket keeps the two names apart, although they are spelled the same [15]. Such macros are called *hygienic*.

### The same idea in another syntax

Rust has macros as well. You have used one since [the first chapter](#chapter-first-program): the exclamation mark in `println!` marks it. Here is `show` in Rust, in `show.rs`:

```rust {file=show.rs}
macro_rules! show {
    ($code:expr) => {{
        let value = $code;
        println!("{} = {:?}", stringify!($code), value);
        value
    }};
}
```

Again a pattern, an arrow and a template. `$code:expr` stands for any expression, and `stringify!` does the work of the quote. Then `main` uses it:

```rust {file=show.rs}
fn main() {
    let sum = show!(1 + 2) * 10;
    show!(sum);
}
```

```console {os="Linux, macOS"}
$ rustc --edition 2024 show.rs
$ ./show
1 + 2 = 3
sum = 30
```

**Windows:** The second command is `.\show.exe` there.

The rule for macros has a small language of its own, with `$` and `:expr`, because Rust's code is no list. Rust's manual names Scheme as the source of its hygienic macros [16].

Python and Go have no macros. In Python, the makers of the language added what you just built: `f"{1 + 2 = }"` gives `1 + 2 = 3`. If you want such a thing in Python, you have to convince them. In Lisp, you write five lines.

This freedom has a price. If everybody extends the language, everybody writes a different one, and a new colleague has to learn yours first. A macro hides what really runs, as the counter showed. So take a function whenever a function can do it, and a macro only when you need the code itself, a new name, or control over what is evaluated.

An AI that writes your code does a similar job: short instructions go in, much code comes out. The questions are the ones you just asked of `show`. What does it turn into, and does anything in there run twice?

## What other languages took from Lisp

Much of what was strange about Lisp has become ordinary. McCarthy's list of the key ideas from 1956 to 1958 reads like a list of chapters of this book [1]:

| Idea | In Lisp | Where you use it today |
|---|---|---|
| Conditional expression: an `if` that has a value | McCarthy needed it for chess moves and thought it was new [1][14] | `a if c else b` in Python, `if` in Rust; Go has only the statement |
| Recursion as an ordinary tool | functions defined by conditions and themselves [14] | everywhere, see chapter @functions-and-lists |
| Functions as values | written with `lambda`, a sign from the mathematician Alonzo Church [1] | `key=len` in Python, and all of chapter @styles |
| Garbage collection | the machine finds what is no longer used when memory runs out [14] | Python, Go; Rust went another way, see chapter @memory |
| Closures | Scheme, 1975 [2][3] | Python, Go, Rust |
| Hygienic macros | from the Scheme family [9] | Rust [16] |
| Programs as data | "the representation of LISP programs as LISP data" [1] | trees such as Python's `ast`, only less directly |

This does not mean that every later language copied from Lisp. Some ideas took long ways round or were found again. But Lisp had most of them together by 1960.

The last row was taken over least, because it needs the parentheses. The Racket team built its whole project on it: "Racket is a programming language for creating new programming languages", they write [4]. The line `#lang racket` at the top of your files is meant literally. Another language could stand there, even one of your own.

> **Remember:** When you type the same pattern for the third time, let a function take it over. Where no function can, you have found a border of your language.

## Exercise: give a query a name

"Terrace, but not in winter" is a question you ask every spring. You want to save it under a name. Create the file `saved.rkt` and begin it with these two lines:

```racket {file=saved.rkt}
#lang racket
(require "query.rkt")
```

### Part A: write the expansion first (10 minutes)

This is what you want to be able to write:

```racket {file=saved.rkt}
(define-query outside (and terrace (not winter)))
```

Afterwards, `outside` should be a function that takes a note and says whether it matches. Write on paper which code this line should turn into. Do not think about the macro yet.

### Part B: write the macro (15 minutes)

Turn your paper into a template with `define-syntax-rule`. Then add these lines at the end. `filter` keeps the notes for which the function says yes, and `map` takes their names:

```racket {file=saved.rkt}
(define notes (read-notes "../aimee/collection"))
(map note-name (filter outside notes))
```

Run it with `racket saved.rkt`. Then compare your paper with what `expand-once` shows.

### Part C: try it without a macro (10 minutes)

In the REPL, after `(require "query.rkt")`, define a function `(save name tree)` instead, and call `(save outside (and terrace (not winter)))`. Predict what happens. Then find out how far you get with a function that only takes the tree, if you put the quote in yourself.

### Part D: on your own (20 minutes)

`(and (and terrace river) (not winter))` has more parentheses than anybody needs. Change `matches?` so that `and` takes any number of parts: `(and terrace river (not winter))`. The pattern `(list 'and parts ...)` collects them all in a list, and `andmap` asks whether a function says yes for each entry. What should `(and)` alone answer? There is no solution here, but [the checks](#how-to-check-your-solution) help.

<details>
<summary>Hints for the solution</summary>

**Part A.** The word `define-query` disappears, and the query gets a quote, because it is data for `matches?`:

```racket
(define (outside note)
  (matches? '(and terrace (not winter)) note))
```

**Part B.** Replace the two things that change from query to query by names:

```racket {file=saved.rkt}
(define-syntax-rule (define-query name tree)
  (define (name note)
    (matches? 'tree note)))
```

To see the expansion, type the rule into the REPL as well:

```racket
> (syntax->datum (expand-once '(define-query outside (and terrace (not winter)))))
'(define (outside note) (matches? '(and terrace (not winter)) note))
```

**Part C.** Racket answers `outside: undefined`. The inputs of a function are evaluated first, and there is no `outside` yet. A function for the tree alone works, and it returns a closure:

```racket
(define (query-for tree)
  (lambda (note) (matches? tree note)))

(define outside (query-for '(and terrace (not winter))))
```

It costs one quote and one word more, and a reader has nothing new to learn. For a few queries, this is the better solution. The macro pays when there are many.

</details>

### How to check your solution

- `racket saved.rkt` prints `'("2026-05-23-terrace-boards.txt" "2026-06-11-roof-cafe.txt")`, the two notes from before.
- The expansion and your paper agree, apart from spaces and line breaks.
- A second query works too. `(define-query in-june (and (since 2026-06) (before 2026-07)))`, applied to the notes that `outside` leaves over, finds only the café on the roof.
- Counter-check: leave out the quote before `tree` in the macro. Racket must complain that `terrace` is unknown.
- Part D: `(and (and terrace (not winter)) (since 2026-05))` and `(and terrace (not winter) (since 2026-05))` find the same two notes, and `saved.rkt` still works. For `(and)`, take one part after the other away from a query. Each step may only add notes, so the last one must not find fewer than the step before.

Saved queries are the idea to take back to Aimee: a name for a frequent question. Such a query must be stored as data and never run as code.

## Summary

- An S-expression is a single thing or a list of S-expressions. The parentheses are the syntax tree, typed by hand.
- In a REPL you try out a program in conversation. A closure is a function that keeps the variables around it. A tail call needs no new place on the stack.
- In a homoiconic language, programs are ordinary data. `read` turns text into data, `eval` runs it, and foreign text must never get that far.
- A macro turns code into code before the program runs. Look at the expansion, above all for code that appears twice.
- Conditional expressions, garbage collection, functions as values and closures were at home in the Lisp family early on.

December, the back room again. Your neighbor asks whether it was only parentheses after all. "Yes", you say, and draw the tree of a query on the back of your paper, and then the parentheses around it. The helmet goes round. Next year's paper says "Smalltalk".

### Review questions

1. Why does Racket need no rule that multiplication comes before addition?
2. Two functions come from the same call `make-counter`, made one after the other. Why do they not disturb each other?
3. What is the difference between `(read ...)` and `(eval (read ...))` for a text that a stranger sent?
4. Why can `show` be a macro in Racket and Rust, but no function in any language of this book?
5. An AI has written you a macro. What do you look at first?

<details>
<summary>Answers</summary>

1. The parentheses always say what belongs together. There is nothing left to decide.
2. Each call makes a new variable `count`, and each closure keeps its own.
3. `read` only builds a list from the text. `eval` carries the list out as a program, with everything you are allowed to do.
4. A function gets the finished value and not the code it came from. A macro gets the code.
5. At its expansion: which code it turns into, and whether a piece of your code appears in it more than once.

</details>

### New terms

S-expression, REPL, closure, tail call, homoiconicity, macro. Short explanations are in the glossary (chapter @glossary).

### What comes next

Between your text and the processor there are more translations than a macro. Chapter @source-to-machine follows a program all the way down to single instructions, and then lets one command build everything that Aimee consists of by now.

## Sources {-}

1. John McCarthy: "History of Lisp", 1979, sections "Introduction", "LISP prehistory" and "The implementation of LISP", <https://www-formal.stanford.edu/jmc/history/lisp/lisp.html>
2. Gerald Jay Sussman, Guy Lewis Steele Jr.: "SCHEME: An Interpreter for Extended Lambda Calculus", MIT, AI Memo 349, December 1975, <https://research.scheme.org/lambda-papers/lambda-papers-scheme-report.html>
3. Common Lisp HyperSpec, section 1.1.2 "History", <https://cs.colostate.edu/meps/HyperSpec/Body/sec_1-1-2.html>
4. Matthias Felleisen, Robert Bruce Findler, Matthew Flatt, Shriram Krishnamurthi, Eli Barzilay, Jay McCarthy, Sam Tobin-Hochstadt: "The Racket Manifesto", SNAPL 2015, <https://users.cs.northwestern.edu/~robby/pubs/papers/manifesto.pdf>
5. Rich Hickey: "A History of Clojure", abstract, 2020, <https://hopl4.sigplan.org/details/hopl-4-papers/9/A-History-of-Clojure>
6. Clojure, "Rationale", <https://clojure.org/rationale>
7. Racket, "PLT Scheme is a Racket", <https://www.racket-lang.org/new-name.html>
8. Racket, download page of version 8.18, <https://download.racket-lang.org/releases/8.18/>
9. "Revised(5) Report on the Algorithmic Language Scheme", section "Introduction", <https://people.csail.mit.edu/jaffer/r5rs/Introduction.html>
10. The Go Programming Language Specification, section "Function literals", <https://go.dev/ref/spec>
11. "Revised(5) Report on the Algorithmic Language Scheme", section 3.5 "Proper tail recursion", <https://groups.csail.mit.edu/mac/ftpdir/scheme-reports/r5rs-html.old/r5rs_22.html>
12. "Don't say 'Homoiconic'", 2018, <https://www.expressionsofchange.org/dont-say-homoiconic/>
13. Python documentation, "ast: Abstract syntax trees", <https://docs.python.org/3/library/ast.html>
14. John McCarthy: "Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I", Communications of the ACM, April 1960, reprint of 1995, <https://informatik.uni-bremen.de/agbkb/lehre/pi3/folien/McCarthy-60.pdf>
15. The Racket Guide, section "Pattern-Based Macros", <https://docs.racket-lang.org/guide/pattern-macros.html>
16. The Rust Reference, chapters "Influences" and "Macros By Example", <https://doc.rust-lang.org/reference/influences.html>

The round in the bicycle workshop, its helmet and all notes are invented.
