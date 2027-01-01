# Reading any language: the rules behind the signs

**Learning goal:** After this chapter you can take a short program in a language that you have never learned, divide it into its parts, say what it does, and look up only what is really new.

**Prerequisites:** chapter @functions-and-lists. You need Python, Go and Rust as before. The other languages of this chapter are only read, so you do not install them.

> **Tested with:** Every program and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8, Rust 1.93.1, gcc 15.2.0, Node.js 22.22.1, Racket 8.18 and GHC 9.10.3. The line in Smalltalk comes from chapter @smalltalk. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## A language you never learned: read it anyway

Edda sells cheese, in a shop and on the web. On the counter stands a sign: "Free shipping from 50." This morning a customer called. She had ordered for exactly 50 and paid 5 for shipping. The student who built the web shop has moved to another country. What is left is a file, and Edda sends it to you, because you "do something with computers".

You open it. It is JavaScript, and you have never learned JavaScript:

```javascript {file=shipping.js}
function shipping(total, express) {
  let cost = 5;
  if (total > 50) {
    cost = 0;
  }
  if (express) {
    cost = cost + 8;
  }
  return cost;
}
```

Take a minute before you read on. What goes in, what comes out? And why did the customer pay?

You can probably say all of it. The function gets a total and a yes or no. Shipping costs 5, or nothing if the total is over 50, and express costs 8 more. The sign says "from 50", and the program says `>`, "more than 50". With `>=`, the customer would have paid nothing.

You have just found a fault in a language that you do not know. How was that possible? The **syntax**, the rules for the form (chapter @first-program), differs from language to language. But the languages borrowed from each other for sixty years, and most of them share the same few ideas: names, values, signs that combine them, something that shows what belongs together. If you know what to look for, you find it again under another spelling.

This is worth more every year. Alone, you live on other people's examples, and they are not always in your language. An AI writes in any language you ask for, and sometimes in one that you did not ask for. Then reading is your part of the work.

## The pieces of a program: names, keywords, literals, signs

A language does not see lines of text. As a first step, it cuts the text into pieces, and Python lets you watch. `pieces.py` is in the folder `reading-code` of the repository [software-development-examples](https://github.com/rbe/software-development-examples), like all programs of this chapter. Give it one line. How many pieces will it find?

```console {os=all}
$ python3 pieces.py "if total>50: cost = 0  # free"
KEYWORD  if
NAME     total
OP       >
NUMBER   50
OP       :
NAME     cost
OP       =
NUMBER   0
COMMENT  # free
```

Nine pieces, and that is all there is in this line. The spaces are gone. `total>50` and `total > 50` are the same to Python, so the spaces inside a line are there for you. (At the *start* of a line they count, as you know.) Almost every language has the same kinds of pieces:

| Piece | What it is | How to recognize it |
|---|---|---|
| **keyword** | a word that belongs to the language, such as `if` or `return` | an editor gives it a color of its own |
| name | a word that somebody chose, such as `total` | everything else that looks like a word |
| **literal** | a value that is written down as it is, such as `50` or `"tea"` | begins with a digit or a quote, or is `true`, `false` |
| operator or bracket | signs that combine, compare or enclose | no letters |
| comment | text for people | after `#`, `//`, `--` or `;`, or between `/*` and `*/` |

There are few keywords. Go has 25 [1], and Python 3.14 has 35, as `keyword.kwlist` says. You can look up all of them in an evening. The names are without limit, and they carry the meaning. That is why you could read Edda's file: the student had called things `total`, `express` and `cost`. With `a`, `b` and `c`, you would have had to work it out.

So when a word is strange to you, ask first: does it belong to the language, or did somebody choose it? Look up a keyword in the manual of the language. For a name, search for the place in the program where it is made.

## What belongs together: brackets, indentation, parentheses

In Edda's file, `cost = 0` happens only if the total is large. How do you see that? A group of statements that belong together is called a **block**, and there are three usual ways to mark one:

![The same decision three times: if the total is over 50, the cost is 0. In Go, curly brackets stand around the inner part. In Python, the inner part is indented. In Racket, parentheses stand around the whole and around each part. In all three drawings, the inner part is a box inside the box of the decision.](../images/blocks.svg)
*Figure: Three spellings, one structure. When you read, look for the boxes first and for the words later.*

Go, Rust, C, JavaScript, Java and many others use curly brackets. The indentation is there too, but only for people, and it can lie. Python takes the indentation itself as the mark, so it cannot lie. Racket puts everything into parentheses, one box inside the other.

You know the Python version. Here is the whole function in Racket, a language from the Lisp family that is a guest in this book later on:

```racket {file=shipping.rkt}
(define (shipping total express)
  (+ (if (> total 50) 0 5)
     (if express 8 0)))
```

Every pair of parentheses is a box, and the first thing in it says what to do with the rest. `(> total 50)` asks whether the total is more than 50. `(if ... 0 5)` gives 0 for yes and 5 for no. `(+ ...)` adds two such results. Read from the innermost box outward, and the strange look is gone.

And where does a statement end? In Python and Go at the end of the line, in C and Rust at the semicolon. When you read, semicolons can be ignored, with one exception that you have met: in Rust, a last line *without* one is the return value.

## Who goes first: precedence and parentheses

`2 + 3 * 4` is 14, because multiplication goes first. This order is called **precedence**: an operator with a higher one takes its neighbors before the others get them. In Go, the whole table has five lines [2]:

| Level | Operators |
|---|---|
| 5, goes first | `*`  `/`  `%` and four for single bits |
| 4 | `+`  `-` and two for single bits |
| 3 | `==`  `!=`  `<`  `<=`  `>`  `>=` |
| 2 | `&&` (and) |
| 1 | `||` (or) |

Read it as three steps: calculate, compare, combine. `total + tip > 50 && express` needs no parentheses, because the sum comes first, then the comparison, then the "and". This order holds in Python, Go, Rust, C and JavaScript alike, and it is nearly all you need.

At the edges, the languages differ. Predict three results in Python:

```python
>>> 7 - 3 - 2
2
>>> 2 ** 3 ** 2
512
>>> -3 ** 2
-9
```

Subtraction goes from left to right, so the first is `(7 - 3) - 2`. Powers go from right to left, so the second is 2 to the power of 9. And in the third, the power is stronger than the minus in front of it [3], so it means "minus 3²".

Now one line that looks harmless in every language, `3 > 2 > 1`:

| Language | Answer | Because |
|---|---|---|
| Python | `True` | it reads "3 > 2 and 2 > 1", as in mathematics [3] |
| JavaScript | `false` | it asks `3 > 2`, gets `true`, and then asks whether `true` is more than 1 |
| C with gcc | `0`, which means no | the same, and with the normal settings no warning |
| Go, Rust | the program is not built | a yes or no cannot be compared with a number |

The same signs, and the opposite answer. An AI that carries a line from Python over to JavaScript can make this mistake, and nothing would tell you. It could be worse: in Smalltalk, `3 + 4 * 10` is 70, because it goes strictly from left to right. A language may decide this as it likes.

> **Remember:** Do not learn the tables by heart. When you read and hesitate, try the line or look it up. When you write and hesitate, put parentheses.

## Calls and declarations: the same content in another order

To *call* a function means to have it run. A **declaration** introduces a name and says what it stands for. These two make up most of a program, and here the languages look most different. The content is the same, though. This is the first line of Edda's function in seven languages:

| Language | First line of the function | A call |
|---|---|---|
| JavaScript | `function shipping(total, express) {` | `shipping(50, false)` |
| Python | `def shipping(total, express):` | `shipping(50, False)` |
| Go | `func shipping(total int, express bool) int {` | `shipping(50, false)` |
| Rust | `fn shipping(total: i32, express: bool) -> i32 {` | `shipping(50, false)` |
| C | `int shipping(int total, bool express) {` | `shipping(50, false)` |
| Haskell | `shipping :: Int -> Bool -> Int` | `shipping 50 False` |
| Racket | `(define (shipping total express)` | `(shipping 50 #f)` |

In each line, look for four things: the name, the inputs, their types, the type of the result. JavaScript, Python and Racket leave the types out. For the others there are two schools. In C, the type stands *before* the name: `int total`. In Go, Rust and Haskell it stands *after* it, sometimes with a colon or two. As soon as you know the school, you can tell in any line which word is the name.

The arrows of Haskell take a moment. Read `Int -> Bool -> Int` like this: a whole number goes in, then a yes or no, and out comes what stands last, a whole number.

A dot usually means "belonging to". `line.trim()` calls the function `trim` that belongs to `line`, and `fmt.Println` is the `Println` from the box `fmt`. In Rust, `::` does the second job, as in `Vec::new()`.

## False friends: the same sign, another meaning

If you have ever learned a foreign language, you know words that look familiar and mean something else. Programming languages have them too, and they are more dangerous than unknown signs, because you do not look them up.

| Sign | Here it means | and there |
|---|---|---|
| `=` | store a value: Python, Go, Rust, C, JavaScript | "is by definition": Haskell; "equal?": SQL |
| `//` | divide without the part after the point: Python | begins a comment: Go, Rust, C, JavaScript |
| `;` | ends a statement: C, Rust, JavaScript | begins a comment: Racket |
| `'a'` | a string: Python, JavaScript | a single character: Go, Rust, C, Haskell |
| `!` | "not": Go, Rust, C, JavaScript | after a name in Rust, as in `println!`: a *macro*, a piece of code that writes code |
| `^` | to the power of: Haskell | something about single bits: Python, Go, C, JavaScript |
| `7 / 2` | 3.5: Python, JavaScript, Haskell | 3: Go, Rust, C, with whole numbers; `7/2`, exactly: Racket |

The last row has cost many people an afternoon. Nobody warns you, because 3 is a perfectly good number.

The order can be a false friend too. The rules of a firewall look like a list that is read from the top until one fits. In pf, the firewall of OpenBSD, the *last* rule that fits decides, unless a rule says `quick`. If the exception comes first and `block all` below it, the exception is gone. The chapter ["Setting Up pf on OpenBSD"](https://github.com/rbe/security-book/blob/main/chapters/setting-up-pf/content/setting-up-pf.md) of the Security Book explains how to read such rules.

> **Tip:** When you change from one language to another for a day, write down each false friend that caught you. The list stays short, and it is worth more than a list of all rules.

## Little syntax, much syntax: what each one costs

Some languages get along with very few rules. Racket has one form, the parentheses. Smalltalk, the guest that you meet in part II, has hardly more than three kinds of messages. Others, such as Rust, have a sign or a keyword for almost everything. Which is better?

Compare Racket and Rust in Edda's function. In Racket, a decision, a calculation and a declaration look alike, so you learn the form in ten minutes and must then read every word. In Rust, `let mut`, `&` and `->` have to be learned, and afterwards you see at a glance what changes, what is only lent and what comes out. Little syntax puts the meaning into the names. Much syntax shows more of it to the eye.

Some of it is there only for comfort. `cost += 8` says the same as `cost = cost + 8`. The British computer scientist Peter Landin described such a construct in 1964 as **syntactic sugar**: a sweeter spelling for something that the language can do anyway [4]. When you meet a sign that you do not know, this is a useful question to look up or to ask an AI: "What would this line be without the sugar?"

You may ask why there are so many languages if they share so much. The signs are the smaller part of the answer. What a language forbids, what it checks and what it does for you behind your back makes the difference, and that is what the rest of this book is about.

## Read the rules themselves: a grammar

What exactly may stand after `if` in Go? You can ask people, or an AI, or read the one place that decides. The manual of each language has a *grammar*, a list of rules for what may stand where. Go's rule for `if` is one line [2]:

```text
IfStmt = "if" [ SimpleStmt ";" ] Expression Block [ "else" ( IfStmt | Block ) ] .
```

It needs four signs:

| Sign | Meaning |
|---|---|
| `"if"` | exactly this text |
| `[ ... ]` | may be left out |
| `( a | b )` | one of the two |
| a word without quotes | has a rule of its own, somewhere else in the manual |

Read it aloud: "if", then perhaps a simple statement with a semicolon, then an expression, then a block. After that, perhaps "else", followed by another `if` or a block. One more sign, `{ ... }`, does not occur here. It means "any number of times, or not at all".

This one line answers questions that you did not have yet. Is `else if` a keyword of its own, like Python's `elif`? No, it is an `else` with another `if` behind it. May the curly brackets be left out if only one statement follows? No, because a `Block` always has them. And there is something new in front of the condition:

```go {file=allowed.go}
	total := 60
	if cost := 5; total > 50 {
		fmt.Println("free instead of", cost)
	} else if total > 20 {
		fmt.Println("only", cost)
	}
```

The rule allows it, and `go run allowed.go` prints `free instead of 5`. Now the counter-check, against the rule. Put this line in the place of the whole `if`:

```go
	if total > 50 fmt.Println("free")
```

```console {os=all}
$ go run allowed.go
./allowed.go:7:16: syntax error: unexpected name fmt, expected {
...
```

The message is the rule from the other side: after the expression, a block has to come, and it starts with `{`. Many error messages become clear as soon as you read them this way.

Other manuals use other signs. Python writes `'if' named_expression ':' block` and so on [5], and `|` means "or" there too. You will write a grammar of your own when Aimee gets a query language, in chapter @query-language, and a program that follows it.

## How to read a program you have never seen

Do not begin at the top and read to the bottom. A program is no novel. These steps work in any language, and they get you far in ten minutes:

1. **What is it for?** The name of the file, the first comment, the output if you can get one.
2. **Where does it start?** Look for `main`. If there is none, it is the code outside all functions, often at the end.
3. **What did somebody write down as it is?** The literals: texts and numbers say more than anything else.
4. **Which boxes are there?** Mark the functions, and read only the first line of each.
5. **Read one function,** the one that the question is about. Inputs, result, decisions, loops.
6. **Look up one sign at a time,** and only if the question depends on it.
7. **Predict, then run.** Change one value and see whether it does what you expect.

Try it. This is Haskell, and nobody has explained it to you:

```haskell {file=late.hs}
-- Which things should be back by now?
data Loan = Loan { thing :: String, days :: Int }

late :: Loan -> Bool
late loan = days loan > 14

main :: IO ()
main = mapM_ (putStrLn . thing) (filter late loans)
  where
    loans = [Loan "ladder" 3, Loan "drill" 20, Loan "tent" 15]
```

What does it print? Write it down, and then compare with the way through the steps.

The comment says what it is for. It starts at `main`. The literals are the best part: a ladder, a drill and a tent, each with a number, and the 14 further up. There are three boxes. `Loan` puts a thing and a number of days together. `late` takes a loan and gives back a yes or no. `main` has a list `loans`, `filter` and `late`. You do not know `mapM_`, and you do not know the dot. But "filter late loans" is almost English.

So the guess is: it prints the things that have been away for more than 14 days.

```text
drill
tent
```

That is right. You still cannot write Haskell, and you do not know why there is a `_` in `mapM_`. For the question "which things does it show?", you did not need it. Would a loan of exactly 14 days be printed? Now you know where to look: it is `>` again, as in Edda's shop.

What about an AI? It knows every language in this chapter, and it is good at step 6: "What does `mapM_` do in this line? One sentence." It can also turn the whole program into Python for you. Then you have two programs, and you can check whether they do the same by running both with the same input. Do steps 1 to 5 yourself first. Otherwise you cannot tell whether its explanation belongs to this program, and [the next chapter](#chapter-ai-as-tutor) shows how convincing a wrong one can be.

## Write it as its people do

Those who read are helped by habits, and each language has its own. Look at how a function with two words in its name is written:

| Language | Custom | Example |
|---|---|---|
| Python, Rust | small letters with `_` [6] [7] | `shipping_cost` |
| Go, JavaScript, Haskell | a capital letter inside | `shippingCost` |
| Racket | a hyphen | `shipping-cost` |

In Racket, the hyphen is part of the name. In all the others, `shipping-cost` would mean "shipping minus cost".

No computer insists on these customs. They still help: a reader who knows them sees at once what is a name and of what kind. For the layout, many languages have a program that settles every question. `gofmt -w shipping.go` puts a file into the one form that all Go programmers use, and `rustfmt` does the same for Rust. Run it before you show your code to anybody.

So when you write in a new language, do not carry the old one along. Read twenty lines of a program that its own people wrote, and imitate them.

## Exercise: four languages in one hour

### Part A: count the pieces (10 minutes)

How many pieces has each of these lines, and which are names? Write it down before you run `pieces.py`.

1. `cost=cost+8`
2. `return price * 2 >= limit`
3. `print(shipping(50, False))`

### Part B: who goes first? (10 minutes)

Predict the results in Python, then try them.

1. `10 - 4 / 2`
2. `not 3 > 2 and 1 > 2`
3. `1 < 5 < 3`

Then write number 2 with parentheses, so that nobody has to think about it.

### Part C: the bill (15 minutes)

You never learned Racket. What does this program print? Use the seven steps.

```racket {file=bill.rkt}
; Who pays how much?
(define (with-tip total)
  (+ total (* total 1/10)))

(define (share total people)
  (/ (with-tip total) people))

(displayln (share 80 4))
```

### Part D: ask the rule (15 minutes)

This is Go's rule for `for`, slightly shortened [2]. `Expression`, `Block` and `SimpleStmt` are the same as before, and `RangeClause` is the loop over a list.

```text
ForStmt   = "for" [ Expression | ForClause | RangeClause ] Block .
ForClause = [ SimpleStmt ] ";" [ Expression ] ";" [ SimpleStmt ] .
```

Which of these four beginnings are allowed? Decide with the rule alone, then try them in a small program.

1. `for {`
2. `for ; i < 3; i++ {`
3. `for i < 5; {`
4. `for i := 0; i < 2; {`

### Part E: on your own (20 minutes)

Look on the web for a short program in a language that you have never seen, 20 to 40 lines. Go through the seven steps, and write down in three sentences what it does. Only then ask an AI to explain it, and compare. Where you differ, find out who is right.

<details>
<summary>Hints for the solution</summary>

**Part A.** 1: five pieces, `cost` twice as a name. 2: six pieces; `return` is a keyword, `price` and `limit` are names. 3: nine pieces, four of them parentheses and one a comma; `print` and `shipping` are names, and `False` is a keyword in Python.

**Part B.** 1: `8.0`, division first. 2: `False`. `not` goes before `and`, so it asks `(not (3 > 2)) and (1 > 2)`. 3: `False`, because 5 is not less than 3. In C, it would be true.

**Part C.** It starts with the last line, outside all functions. `share` gets 80 and 4. It calls `with-tip`, which adds a tenth: 88. Divided by 4, that is 22.

**Part D.** 1 is allowed, because everything between `for` and the block may be missing: it is a loop without an end. 2 is allowed, because the first part of a `ForClause` may be missing. 3 is not: a single expression has no semicolon, and a `ForClause` needs two. 4 is allowed, because the last part may be missing.

</details>

### How to check your solution

- Parts A to C: `python3 pieces.py "..."`, the Python prompt, and the number 22.
- Part D: `go run` accepts three programs. For the third it says `expected for loop condition`.
- Part E: you can name one sign that you looked up, and one that you left alone because the question did not depend on it.

## Summary

- Languages differ in spelling and share most of their ideas. Look for the idea, then for how it is written here.
- A program consists of keywords, names, literals, operators and comments. The names carry the meaning.
- Blocks are marked by brackets, indentation or parentheses. Find the boxes first.
- Calculate, compare, combine: this order holds almost everywhere. When in doubt, use parentheses.
- In a first line, look for name, inputs, types and result. The type stands before the name or after it.
- Beware of familiar signs in an unfamiliar language.
- The grammar in the manual decides what is allowed, and one line of it answers many questions.
- Read with a question: purpose, start, literals, boxes, one function, one sign at a time, then predict and run.

Edda changed one character, with you on the telephone. The customer got the 5 back and a piece of mountain cheese. You got one too, for a language that you still have not learned.

### Review questions

1. You see the word `defer` in a program in Go. How do you find out whether it is a keyword or a name, and what do you do then?
2. What is the difference between the indentation in Python and in Go?
3. Somebody turns `if 0 < x < 10:` from Python into `if (0 < x < 10)` in JavaScript. What goes wrong?
4. In which part of `fn late(days: i32) -> bool` do you find the result?
5. A rule in a manual says `"return" [ Expression ]`. May `return` stand alone?
6. Why is it better to go through the first steps yourself before you ask an AI?

<details>
<summary>Answers</summary>

1. Look at the list of 25 keywords in the manual, or see how the editor colors it. It is a keyword, so its meaning is in the manual. If it were a name, you would search for its declaration in the program.
2. In Python, it decides what belongs to a block. In Go, the curly brackets decide, and the indentation only shows it.
3. JavaScript first asks `0 < x` and gets true or false. It then compares this with 10, and the answer is always true. It has to be `0 < x && x < 10`.
4. After the arrow: `bool`, a yes or no.
5. Yes, because what stands in square brackets may be left out.
6. You then have something to compare its answer with. Without that, a wrong explanation looks like a right one.

</details>

### New terms

keyword, literal, block, precedence, declaration, syntactic sugar. Short explanations are in the glossary (chapter @glossary).

### What comes next

You can now find your way through a page that somebody else wrote, and you know which questions are left over. For those there is a tutor who never gets tired, knows every language, and is sometimes wrong without blushing. Chapter @ai-as-tutor shows how to learn from it anyway.

## Sources {-}

1. The Go Programming Language Specification, "Keywords", <https://go.dev/ref/spec#Keywords>
2. The Go Programming Language Specification, "Operator precedence", "If statements" and "For statements", <https://go.dev/ref/spec#Operator_precedence>
3. The Python Language Reference, "Expressions", <https://docs.python.org/3/reference/expressions.html>
4. P. J. Landin: "The mechanical evaluation of expressions", The Computer Journal, volume 6, number 4, 1964, <https://jhc.sjtu.edu.cn/~yutingwang/files/fp/landin-1964.pdf>
5. The Python Language Reference, "Full Grammar specification", <https://docs.python.org/3/reference/grammar.html>
6. Python, PEP 8, "Style Guide for Python Code", section "Function and Variable Names", <https://peps.python.org/pep-0008/>
7. Rust API Guidelines, "Naming", <https://rust-lang.github.io/api-guidelines/naming.html>

Edda, her shop and the customer are invented.
