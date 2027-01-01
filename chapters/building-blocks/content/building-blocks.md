# The building blocks: variables, conditions and loops

**Learning goal:** After this chapter you can solve a small task with variables, conditions and loops, and you recognize these blocks in Python, Go and Rust.

**Prerequisites:** chapter @first-program. You need your folder `aimee` with the repaired `aimee.py` and the file `notes.txt`. Go and Rust are needed only in [the last section](#the-same-blocks-in-go-and-rust) and for one loop of the exercise.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8 and Rust 1.93.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. What is said about the command line of macOS and about PowerShell comes from the documentation. State: December 2026.

## Where is that note? From a task to single steps

Saturday, five minutes to one. The library closes at one, and the librarian would like to see your library card. You have no idea where it is, but you know that you told Aimee. You even remember the answer on the screen: `Noted:`. You call home and have somebody read `notes.txt` to you: a note about a bike lock, then a long silence, because five lines are empty, then three more notes. No library card.

On the evening when you wanted to note it, the doorbell had rung. You pressed Enter, went to the door, came back and saw the confirmation. It was correct, too. Aimee had noted exactly what it was given, which was nothing.

So Aimee needs some judgment. This is what it shall do by the end of the chapter:

1. Take the note directly from the command line, because a note that takes one line is more likely to be written at all.
2. Refuse an empty note, and say so.
3. Say how many notes there are, so that you see whether the new one arrived.

The computer cannot do anything with "refuse an empty note". It needs steps so small that each one is either a single action, a question with the answer yes or no, or a repetition. Getting from the task to these steps is a large part of programming, and it needs no computer. Take the third wish. How would *you* count the notes, if somebody handed you the file printed on a long strip of paper and you could see only one line at a time?

```text
Start with 0 in your head.
For each line on the strip:
    If there is something on the line:
        Add 1 to the number in your head.
Say the number.
```

Everything this chapter teaches is in these five lines. The number in your head is a *variable*. "If there is something" is a *condition*. "For each line" is a *loop*. The indentation shows what belongs to what.

Taking a task apart like this has a name, **stepwise refinement**. Niklaus Wirth, who also created the language Pascal, described it in 1971 with a puzzle on a chessboard: in each step, you replace one or several instructions by more detailed ones, until all of them can be said in a programming language [1]. "Count the notes" was such an instruction. Now it is five lines, and each of them is almost Python.

These few blocks carry you a long way, because every small task can be taken apart into them. They also give you the questions for a program that somebody else wrote, whether a person or an AI: what does it remember, what does it decide, what does it repeat, and when does it stop?

## Variables and assignment

For small experiments, you do not need a file. Start Python without the name of a program, and it waits for single statements:

```console {os=all}
$ python3
```

It shows `>>>` and carries out each line as soon as you press Enter. If a line has a result, Python prints it, without any `print`. Do not type the `>>>`. When you have had enough, type `exit()`.

In the last few weeks, you have also been noting what a telescope costs, so let us work with that:

```python
>>> price = 240
>>> price
240
```

`240` is a **value**: a piece of data that a program works with. `price` is a **variable**: a name under which the program finds a value again. The line `price = 240` is an **assignment**: it stores the value on the right under the name on the left.

The sign `=` causes trouble because it is known from school, where it states that two things are equal. Here it gives an order: work out the right side, then store the result under the name on the left. That is why this line makes sense, although a math teacher would strike it out:

```python
>>> price = price + 20
>>> price
260
```

Python takes the old value 240, adds 20 for the shipping, and stores the result under the same name. The old value is no longer there. Nothing on the screen tells you about it, just as the `"w"` in [the last chapter](#chapter-first-program) did not.

Now predict the last line of this experiment before you type it:

```python
>>> other_shop = price
>>> price = 300
>>> other_shop
260
```

`other_shop` was given the value that `price` had at that moment. No connection between the two names remains. If you expected 300, you read `=` as "is always equal to", as in a spreadsheet, where a cell follows another one. A variable does not follow. Between numbers and texts, this is all there is to it. For larger things such as lists, there is more to say, and chapter @memory says it.

When you cannot see what a program does, put the variables in a table and walk through it with a pencil:

| After the line | `price` | `other_shop` |
|---|---|---|
| `price = 240` | 240 | does not exist yet |
| `price = price + 20` | 260 | does not exist yet |
| `other_shop = price` | 260 | 260 |
| `price = 300` | 300 | 260 |

It looks childish, and it finds mistakes that an hour of staring does not.

### Names

A name consists of letters, digits and `_`, does not begin with a digit, and contains no spaces. Python distinguishes upper and lower case: `Price` is a stranger to `price`. Words that belong to the language, such as `if`, are taken.

To the computer, `p` would do as well as `price`. You choose the name for the person who reads the line in half a year, and that is usually you. Be careful with code from an AI here too: a variable called `total_notes` holds whatever was assigned to it. The name is a promise, much like a comment.

## Basic types: numbers, strings, true and false

A value has a **type**, which says what kind of value it is and what can be done with it. Ask Python:

```python
>>> type(240)
<class 'int'>
>>> type(19.9)
<class 'float'>
>>> type("240")
<class 'str'>
>>> type(True)
<class 'bool'>
```

| Type | What it is | Examples |
|---|---|---|
| `int` | whole number, from *integer* | `240`, `0`, `-5` |
| `float` | number with a decimal point | `19.9`, `0.5` |
| `str` | **string**: a text, that is, characters in a row | `"240"`, `"Mill Street 4"`, `""` |
| `bool` | **Boolean value**: either true or false, nothing else | `True`, `False` |

The third line is the one to look at. `240` and `"240"` look alike on paper. The first is a number, the second a text made of three characters that happen to be digits. The quotes decide. An empty string `""` is a perfectly good string as well. It has no characters, and that was the whole trouble at the library.

### The same sign, another meaning

The type decides what an operation does. Predict both results:

```python
>>> 240 + 35
275
>>> "240" + "35"
'24035'
```

Between numbers, `+` adds. Between strings, it joins, which is how `note + "\n"` got its end of line in [the last chapter](#chapter-first-program). Python prints strings with single quotes. They mean the same as double ones. And if you mix the types?

```python
>>> "240" + 35
TypeError: can only concatenate str (not "int") to str
```

This is only the last line of the message, and the outputs of later experiments are shortened in the same way. To *concatenate* means to join. Python could guess whether you want 275 or `24035`. It refuses to, and you should be grateful, because a wrong guess would travel on through your program without a sound.

### From text to number and back

So you say what you want. `int(...)` makes a whole number from a text, `float(...)` one with a decimal point, and `str(...)` makes a text from a number:

```python
>>> int("240") + 35
275
>>> "Months: " + str(7)
'Months: 7'
```

The way to text always works. The way to a number works only if the text is one:

```python
>>> int("35 euros")
ValueError: invalid literal for int() with base 10: '35 euros'
```

`TypeError` and `ValueError` are easy to keep apart. In the first case, the kind of value was wrong. In the second, the kind was right, a text, but this particular text does not fit.

There is one more surprise that you should meet here and not in an invoice:

```python
>>> 0.1 + 0.2
0.30000000000000004
```

Numbers with a decimal point are stored with limited accuracy. Chapter @numbers-and-text shows where the 4 at the end comes from. Until then, count money in cents, as a whole number.

## Expressions and operators

`price + 20` is an **expression**: a piece of code that Python works out to one value. A single `240` is an expression, and so is a long calculation. Wherever a value may stand, an expression may stand too, for example on the right side of an assignment or between the brackets of `print`.

The signs that combine values are called **operators**. For numbers there are the usual ones and two that school calls "division with remainder":

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+`  `-`  `*` | plus, minus, times | `7 * 35` | `245` |
| `/` | divide, always gives a `float` | `240 / 35` | `6.857142857142857` |
| `//` | divide, without the part after the point | `240 // 35` | `6` |
| `%` | the remainder of that division | `240 % 35` | `30` |

If you save 35 a month for a telescope that costs 240, then after 6 months 30 are still missing. `//` and `%` tell you this in two short expressions.

Multiplication comes before addition, as in school, so `2 + 3 * 4` is 14 and `(2 + 3) * 4` is 20. The complete order fills a long table in the manual [2]. Nobody has to know it by heart. Put brackets where you would hesitate, because the next reader will hesitate in the same place.

### Comparing

A comparison is a question, and its value is `True` or `False`:

```python
>>> saved = 210
>>> saved < 240
True
>>> "Paint" == "paint"
False
```

| Operator | Question |
|---|---|
| `==` | equal? |
| `!=` | different? |
| `<`  `>` | less? greater? |
| `<=`  `>=` | less or equal? greater or equal? |

`==` with two signs asks, `=` with one sign stores. The second experiment shows that strings are equal only if every character is the same. A capital letter is a different character, and a space at the end is one too. You will need that in a moment.

Now predict these two:

```python
>>> 9 < 10
True
>>> "9" < "10"
False
```

Strings are compared like words in a dictionary, character by character from the left, and `1` comes before `9`. Python never gets to the zero. A list of numbers that is sorted as 1, 10, 2, 3 has this cause: somebody forgot that they were texts.

### Combining: and, or, not

Three operators work with Boolean values:

| Expression | is `True` when |
|---|---|
| `a and b` | both are true |
| `a or b` | at least one is true |
| `not a` | `a` is false |

```python
>>> day = "Monday"
>>> day == "Saturday" or day == "Sunday"
False
```

In spoken English we say "if the day is Saturday or Sunday", and it is tempting to write it like that:

```python
>>> day == "Saturday" or "Sunday"
'Sunday'
```

There is no error message, and the answer is no answer. Python reads two separate questions: is the day equal to Saturday? No. Or `"Sunday"`? That is a string all by itself, and where Python needs a yes or no, it takes every string as true that is not empty. So a condition written this way holds on every day of the week. Both sides of an `or` need a complete question.

You will often see this rule used on purpose, above all in code from an AI: `if note:` means "if `note` is not empty". This book writes the comparison out.

## Conditions: if, else and match

A **condition** is an expression that is true or false and decides whether a part of the program runs. Leave Python with `exit()`, and give Aimee its first decision. The program needs one more tool, which it fetches at the top, right below the first comment:

```python {file=aimee.py}
import sys
```

`sys` belongs to Python and holds what concerns the running program itself. In Go and Rust you have already seen such lines. The decision goes between `note = input("> ")` and the comment about the `"a"`:

```python {file=aimee.py}
# Cut spaces off both ends. A note of spaces only is empty too.
note = note.strip()
if note == "":
    sys.exit("A note needs some text. Nothing was saved.")
```

`note.strip()` gives you the text without the spaces at its two ends. It does not change `note`, it hands over a new string, and so the result has to be assigned. The spaces between the words stay.

Then comes the question. After `if` stands a condition, and after it a colon. The indented lines below belong to it. They run only if the condition is true. `sys.exit(...)` shows a message and ends the program at once [3], so nothing after it gets a chance to write into the file.

Predict what happens with only Enter, and what happens with three spaces. Then run it:

```console {os=all}
$ python3 aimee.py
What should I remember?
> 
A note needs some text. Nothing was saved.
```

The program *says* that nothing was saved. You know by now what to do with such a sentence: look into `notes.txt`. Then do the counter-check, because a program that refuses everything would pass this test as well:

```console {os=all}
$ python3 aimee.py
What should I remember?
> The library card is in the desk drawer.
Noted: The library card is in the desk drawer.
```

The order of the four lines matters. Put the comparison before the `strip`, and a note of three spaces passes the check, is cut to nothing afterwards, and lands in the file as an empty line. Clean first, then check, then use.

### Two ways, or more

Often something else should happen when the condition is false. That is what `else` is for, and `elif`, short for "else if", asks a further question:

```python
if months == 0:
    print("You can buy it today.")
elif months <= 12:
    print("This year.")
else:
    print("Is there a smaller one?")
```

Python goes through the questions from top to bottom, takes the *first* one that is true, and skips the rest. So exactly one of the three texts appears. Swap the first two questions, and "You can buy it today." never appears again, because 0 is also at most 12. No message will tell you.

Mistakes in conditions sit at the border. Whether `<` or `<=` is right makes no difference for 5 or for 40 months. It shows only at 12. So test a condition with three values: one just below the border, the border itself, and one just above. For an AI's conditions, this is the quickest check there is.

### What the indentation does

In Python, the spaces at the start of the line are part of the program. Compare these two:

```python
if note == "":
    print("A note needs some text.")
    sys.exit()
```

```python
if note == "":
    print("A note needs some text.")
sys.exit()
```

The second version ends *always*, whatever the note says, because the last line no longer belongs to the `if`. The Python tutorial recommends four spaces and no tabs [4]. Most editors insert them when you press Tab in a `.py` file.

### match: one value, many cases

When a single value decides between many cases, a chain of `elif` becomes tedious. `match` lays the cases out below each other. Save this as `bins.py`:

```python {file=bins.py}
# Is it bin day?
day = input("Which day is it? ")

match day:
    case "Thursday":
        print("Put the bins out.")
    case "Saturday" | "Sunday":
        print("Nobody comes at the weekend.")
    case _:
        print("Not today.")
```

Python compares `day` with each `case` and carries out the first one that fits. The `|` means "or", and here the short form is right. `_` fits everything, so it stands last and catches what is left over [4].

```console {os=all}
$ python3 bins.py
Which day is it? Sunday
Nobody comes at the weekend.
$ python3 bins.py
Which day is it? thursday
Not today.
```

The second answer is wrong, and the bins stay full for another week. To the program, `thursday` is not `Thursday`. It is also not Monday, but the program has no way of saying "I do not know this day", because `case _` treats a wrong word like a normal weekday. When you write the case for everything else, ask yourself what could end up in there.

## Loops: for, while and when to stop

A **loop** repeats a part of the program. There are two kinds, and the difference is a question you can ask before writing: is it clear beforehand what is to be gone through?

The idea is older than any computer that could run it. In 1843, Ada Lovelace wrote notes on the Analytical Engine, a calculating machine that Charles Babbage had designed and never finished. In them, a *cycle* is "any set of operations which is repeated more than once", and a plan for calculating certain numbers, the Bernoulli numbers, goes through the same steps again for every further number [5]. Many call this plan the first program. Historians argue about that title, because Babbage had sketched 26 such examples between 1836 and 1841 [6]. They also argue about how much of the plan was Lovelace's own work. The archives speak for Lovelace [7].

### for: once for each

`for` takes one thing after another out of a collection and runs the indented lines for each of them. Save this as `months.py`:

```python {file=months.py}
for month in range(1, 4):
    print("Month", month)
```

```console {os=all}
$ python3 months.py
Month 1
Month 2
Month 3
```

`month` is a normal variable, and the loop assigns the next value to it before each round. `range(1, 4)` supplies the numbers from 1 up to, but not including, 4. This end takes some getting used to. Being off by one round is so common that it has a name, *off-by-one error*. The remedy is the same as for conditions: look at the first and the last round.

An open file can be gone through as well. It hands over one line per round, just like the strip of paper at the beginning. Add this to the end of `aimee.py`:

```python
count = 0
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        count += 1

print("Notes so far:", count)
```

Without the `"a"`, `open` opens the file for reading only. `count += 1` is the short form of `count = count + 1`, and you will find it in Go and Rust as well. Pay attention to the three levels of indentation: the `for` belongs to the open file, the addition belongs to the `for`, and the `print` belongs to neither of them. It runs once, when everything is over.

Where does `count = 0` have to stand? In front of the loop. Inside it, the counter would start from 0 in every round, and the result would be 1, no matter how long the file is. "Start before, change inside, use after" is a pattern that you will see in nearly every loop that calculates something.

```console {os=all}
$ python3 aimee.py
What should I remember?
> The library books are due on 12 January.
Noted: The library books are due on 12 January.
Notes so far: 11
```

Your number will be different, because it depends on what you have written so far. But is it right? The file from the example looks like this:

```console {os="Linux, macOS"}
$ cat -n notes.txt
     1	The bike lock code is in the blue folder.
     2	
     3	
     4	
     5	
     6	
     7	The spare key is with the neighbors.
     8	The dentist moved to Mill Street 4.
     9	Paint in the hall: chalk white, two coats.
    10	The library card is in the desk drawer.
    11	The library books are due on 12 January.
```

**Windows:** Open `notes.txt` in the editor and count the lines there.

Eleven lines, six notes. The loop works perfectly and counts the wrong thing. The strip of paper had one more step, "if there is something on the line", and it is missing here. You will add it yourself in the exercise. Until then, Aimee exaggerates.

### while: as long as

How many months do you have to save for the telescope? You could divide, but suppose you do it the way you would with a jar: put 35 in, look whether it is enough, put 35 in again. How many rounds that takes is what you want to find out, so you cannot say it beforehand. That is a case for `while`. Save this as `saving.py`:

```python
# How many months until the telescope is paid for?
price = int(input("Price: "))
monthly = int(input("Saved per month: "))

months = 0
saved = 0
while saved < price:
    saved += monthly
    months += 1

print("Months:", months)
```

`while` asks its condition *before* every round. If it is true, the indented lines run, and then Python goes back up and asks again. If it is false, the program goes on below the loop.

![Flow of the loop in saving.py: months and saved start at 0. The question "saved < price?" follows. If true, saved grows by monthly and months by 1, and the way leads back to the question. If false, the result is printed.](../images/loop.svg)
*Figure: The way back leads to the question, and only the question leads out. In the program text, the way back is invisible.*

```console {os=all}
$ python3 saving.py
Price: 240
Saved per month: 35
Months: 7
```

Now test the border. With 7 months at 35 you have exactly 245, so what does the program say for a price of 245? And for a price of 0? Follow the arrows in the figure before you run it. The answers are 7 and 0. At 245, `245 < 245` is false, and the loop ends in time. At 0, the very first question is false, and the loop does not run even once. A loop that runs zero times is no mistake. Often it is the case that somebody forgot to think about.

### When it does not stop

Run `saving.py` again and save nothing at all:

```console {os=all}
$ python3 saving.py
Price: 240
Saved per month: 0
```

And then? Nothing. No error, no result, only the cursor. The program is hard at work: it adds 0 to 0, sees that 0 is less than 240, and goes around again. This is an *endless loop*. Hold down Ctrl and press C. This stops a running program on all three systems:

```console {os="Linux, macOS"}
^CTraceback (most recent call last):
  File "/home/you/aimee/saving.py", line 9, in <module>
    months += 1
    ^^^^^^
KeyboardInterrupt
```

The message looks like an error, but it only reports that somebody interrupted the program from the keyboard, and where it was at that moment. With you, it may be another line of the loop. For a program that hangs, this is useful: it shows you *which* loop does not end.

A loop ends if each round brings it closer to its end. For every `while` that you write or receive, ask two questions: which variable in the condition changes inside the loop? And does it always change in the right direction? Here `saved` grows by `monthly`, and if `monthly` is 0 or less, it does not grow. So the program has to refuse such a value before the loop:

```python {file=saving.py}
# Without this check, the loop below may never end.
if monthly <= 0:
    sys.exit("That way it takes forever.")
```

Put `import sys` below the first comment, and the check in front of `months = 0`. Then run it with 0, with -5, and as a counter-check with 35.

Some loops are meant to run without an end, for example in a program that waits for requests day and night. They are written `while True:`. If one should end after all, `break` leaves the loop from the middle.

> **Careful:** An endless loop that only calculates makes your computer warm. One that writes to a file fills the disk. Before you try out a loop that writes, make sure that it ends.

## Input and output

A program that nobody can tell anything, and that tells nobody anything, is of little use. **Input and output** is the name for both directions: everything that comes into a program from outside, and everything that it gives away. Until now, Aimee knows three ways: you type an answer, it writes on the screen, and it reads and writes a file.

### Arguments: say it when you start

The first wish from the beginning is still open: the note should go directly on the command line. You know this way from the other side. In `cat notes.txt`, `notes.txt` is an *argument*, a word that a program is given when it starts. Aimee can see its own arguments. Replace the two lines that ask and read:

```python {file=aimee.py}
if len(sys.argv) > 1:
    # Everything after the name of the program is the note.
    note = ""
    for word in sys.argv[1:]:
        note = note + " " + word
else:
    print("What should I remember?")
    note = input("> ")
```

`sys.argv` holds the words you typed after `python3`, in their order [3]. It is a *list*, and [the next chapter](#chapter-functions-and-lists) is about lists. For now, three things are enough:

| Code | What it gives |
|---|---|
| `sys.argv` | all words, and the first one is the name of the program itself: `aimee.py` |
| `len(sys.argv)` | how many there are |
| `sys.argv[1:]` | all of them except the first |

If there is more than one word, you typed a note after the name. The loop takes one word after another and hangs it onto `note`, with a space in front. The first word gets a space in front too, and `note.strip()` cuts that off further down. If there is only the name, Aimee asks as before.

Before you run it, walk through it with the pencil, for `python3 aimee.py Buy milk`:

| Round | `word` | `note` afterwards |
|---|---|---|
| before the loop | | `""` |
| 1 | `"Buy"` | `" Buy"` |
| 2 | `"milk"` | `" Buy milk"` |

```console {os=all}
$ python3 aimee.py Buy milk
Noted: Buy milk
Notes so far: 12
```

Without an argument, it still asks. And with an argument that is empty?

```console {os="Linux, macOS"}
$ python3 aimee.py ""
A note needs some text. Nothing was saved.
```

The check stands behind both ways, so it catches both. If you had put it into the `else`, this one would have slipped through.

### The command line reads first

Sooner or later you will note something like this:

```console {os="Linux, macOS"}
$ python3 aimee.py Don't forget the milk.
> 
```

That `>` looks like Aimee, but Aimee has not even started. The command line itself reads your words before the program gets them. To it, the `'` opens a quotation, and it is waiting for the end of it. Ctrl and C gets you out. Other characters have a meaning there too:

| You type | What happens on Linux |
|---|---|
| `Don't` | the command line waits for a second `'` |
| `Buy milk > bread` | the note is `Buy milk`, and the answer of Aimee goes into a new file `bread` |
| `*` | the note consists of the names of all files in the folder |
| `"New hose: $15"` | the note is `New hose: 5`, because `$1` stands for something else, which is empty here |

The last line is the worst, because it looks right. Put a note with such characters into quotes: into `"..."` if it contains a `'`, and into `'...'` if it contains a `$`. PowerShell also replaces what follows a `$` within double quotes, and leaves single quotes alone [8]. If the note contains both, start Aimee without an argument and type it at the question. There, nobody reads along.

### Input is text, and it can be anything

`input` always gives you a string, also when you type `240`. The words in `sys.argv` are strings, and so is every line of a file. Whoever wants to calculate has to convert, and whoever converts has to expect that it fails. Try `saving.py` with a price of `35 euros`:

```console {os=all}
$ python3 saving.py
Price: 35 euros
Traceback (most recent call last):
  File "/home/you/aimee/saving.py", line 4, in <module>
    price = int(input("Price: "))
ValueError: invalid literal for int() with base 10: '35 euros'
```

This is not nice, but it is honest. The program stops before it calculates with nonsense. How it can catch this error and ask again is a subject of chapter @files-and-errors. There you will also deal with the end of input, at which Aimee still stops with an `EOFError`, as in the last exercise. It writes nothing then, so no harm is done.

The person at the keyboard means no harm, but types "35 euros", or nothing, or -5. You have now met all three. Once a program is used by strangers, some of them will try out on purpose what it does not expect. The habit is the same in both cases: at the place where something comes in, decide what you accept, and refuse the rest *before* you use it.

Aimee still has a hole of this kind. Between quotes, the command line of Linux also accepts a line break. One note then becomes two lines in the file and is counted twice. Checking input continues in [the next chapter](#chapter-functions-and-lists). What strangers can do with an unchecked input is the subject of the chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book.

> **Remember:** Every input is text at first, and it can be any text. Convert it, check it, and only then use it.

## The same blocks in Go and Rust

Now the telescope once more in the two other languages. You will not write these programs by yourself yet. You should recognize the blocks in them. The complete programs are in the repository [software-development-examples](https://github.com/rbe/software-development-examples), in the folder `building-blocks`. Copy `saving.go`, `saving.rs` and `bins.rs` from there into your folder. This is the core of `saving.go`:

```go {file=saving.go}
	months := 0
	saved := 0
	for saved < price {
		saved += monthly
		months++
	}

	fmt.Println("Months:", months)
```

Two assignments, a loop with its condition, two additions, one output. Go has no `while`. The word `for` does both jobs, and with only a condition behind it, it is Python's `while` [9]. `months++` adds 1. Curly brackets show what belongs to the loop, and the indentation is only for people. And `:=` creates a new variable, whereas a plain `=` changes one that exists. This difference would have saved many a Python program, where a misspelled name on the left side of `=` silently creates a second variable.

The core of `saving.rs`:

```rust {file=saving.rs}
    let mut months = 0;
    let mut saved = 0;
    while saved < price {
        saved += monthly;
        months += 1;
    }

    println!("Months: {months}");
```

You can read this without help. `let` creates a variable. `mut` you know from [the last chapter](#chapter-first-program): without it, a variable keeps its first value forever [10]. Leave it out at `months`, and the compiler objects:

```console {os=all}
$ rustc --edition 2024 saving.rs
error[E0384]: cannot assign twice to immutable variable `months`
```

The message goes on and even names the cure, `let mut months`. In Go and Python, every variable may change. In Rust, you see at the first line which ones do, and when you read a long program written by somebody else, that is a gift.

### What fixed types change

The biggest difference is not in the core. It is at the beginning, where the text turns into a number. In Go:

```go {file=saving.go}
	fmt.Print("Saved per month: ")
	input.Scan()
	monthly, err := strconv.Atoi(input.Text())
	if err != nil {
		log.Fatal(err)
	}
```

`strconv.Atoi` is Go's `int(...)`. As with opening a file, it returns two things, the number and a possible error, and you have to say what happens then. In Rust:

```rust {file=saving.rs}
    let monthly: i32 = line.trim().parse().expect("not a whole number");
```

`parse` turns the text into a number, and `expect` ends the program with this message if that fails. `i32` is the type, a whole number of a fixed size. The size matters, and chapter @numbers-and-text shows what happens when a number does not fit. Usually Go and Rust find out the type themselves, as with `months`. Here Rust has to be told what `parse` is supposed to produce.

What is this good for? Suppose you forget the conversion. In Python, that is `monthly = input("Saved per month: ")`. The program starts, asks both questions, and stops with a `TypeError` at the first line that compares `monthly` with a number. If that line is in a part that is rarely used, the mistake waits there until somebody needs it. The same mistake in Go:

```console {os=all}
$ go run saving.go
# command-line-arguments
./saving.go:30:16: invalid operation: monthly <= 0 (mismatched types string and untyped int)
./saving.go:37:3: invalid operation: saved += monthly (mismatched types int and string)
```

No question was asked, because there is no program yet. Go lists both places where a text would have been treated like a number. Rust refuses in the same way.

In Go and Rust, a variable has a type, and it keeps it. In Python, only the *value* has a type, and the name may stand for a number now and for a text a line later:

| Statement, when `price` was a whole number | Python | Go | Rust |
|---|---|---|---|
| `price = 260` | allowed | allowed | only with `mut` |
| `price = "cheap"` | allowed | refused by the compiler | refused by the compiler |
| `price + "35"` | error when the line runs | refused by the compiler | refused by the compiler |

The compiler checks types, not sense. A telescope for -240 passes in all three languages, and so does the endless loop.

### match in Rust: no case left out

Go calls its version `switch`. Rust has `match` like Python, and it is stricter. In `bins.rs`, the day is written into the program, to keep it short:

```rust {file=bins.rs}
    let day = "Thursday";

    match day {
        "Thursday" => println!("Put the bins out."),
        "Saturday" | "Sunday" => println!("Nobody comes at the weekend."),
        _ => println!("Not today."),
    }
```

Delete the line with `_`. Python would accept that and do nothing on a Monday. Rust answers:

```console {os=all}
$ rustc --edition 2024 bins.rs
error[E0004]: non-exhaustive patterns: `&_` not covered
```

*Exhaustive* means that every possible case is dealt with [11]. There are more strings than anybody can list, so Rust insists on a line for the rest. It cannot know whether the answer in that line is any good. It only makes sure that you thought about it for as long as it takes to type the line.

### The blocks side by side

| Block | Python | Go | Rust |
|---|---|---|---|
| New variable | `count = 0` | `count := 0` | `let mut count = 0;` |
| Change it | `count += 1` | `count++` | `count += 1;` |
| Condition | `if note == "":` | `if note == "" {` | `if note == "" {` |
| Otherwise, if | `elif` | `else if` | `else if` |
| Many cases | `match` | `switch` | `match` |
| Repeat 1, 2, 3 | `for n in range(1, 4):` | `for n := 1; n < 4; n++ {` | `for n in 1..4 {` |
| Repeat as long as | `while` | `for` with a condition | `while` |
| Text to whole number | `int(text)` | `strconv.Atoi(text)` | `text.parse()` |

Python's `and`, `or` and `not` are written `&&`, `||` and `!` in the other two. One row needs an explanation: Go's `for` with two semicolons holds three things: the start, the question before every round, and the step after every round. It is a `while` with everything about the counter in one line.

When you get a page of Go that you did not write, cover the unknown words and look for these rows. You will not understand everything, but you will be able to say where it decides, where it repeats, and what makes it stop. The questions to ask about it follow from there.

## Exercise: how often, and does it stop?

You will predict loops, repair Aimee's counting, and build a program that never ends, on purpose. Everything happens in the folder `aimee`.

### Part A: predict three loops (10 minutes)

How many lines does each of these print, and what are the first and the last one? Write it down before you run anything. The first two are in Python:

```python {file=loop_a.py}
for number in range(2, 6):
    print("A", number)
```

```python {file=loop_b.py}
left = 10
while left > 0:
    print("B", left)
    left -= 3
```

The third is in Rust, and you have not seen its form in a program yet, only in the table:

```rust {file=loop_c.rs}
fn main() {
    for number in 1..4 {
        println!("C {number}");
    }
}
```

Save them as `loop_a.py`, `loop_b.py` and `loop_c.rs`, and run them. Then change one character in each, so that it prints exactly one line more.

### Part B: count notes, not lines (15 minutes)

Aimee still counts the empty lines. Repair the loop in `aimee.py`. You need one condition, and you know everything for it. A hint before you begin: each `line` still has its end of line, so an empty line from the file is not equal to `""`.

Decide beforehand how you will notice that it works. What number do you expect, and how did you find it without Aimee?

### Part C: a loop that never ends (10 minutes)

1. Write a program `forever.py` that prints a counter, 1, 2, 3 and so on, and never stops. It must not write to a file.
2. Start it, and stop it with Ctrl and C. How far did it get?
3. Change one line so that it stops after 5. Which of the two questions from [the section on loops](#loops-for-while-and-when-to-stop) did you answer with it?

<details>
<summary>Hints for the solution</summary>

**Part A.** Loop A prints 4 lines, from `A 2` to `A 5`, because 6 is not included. Loop B prints 4 lines: `B 10`, `B 7`, `B 4`, `B 1`. After that, `left` is -2, and the question `left > 0` is false. Loop C prints 3 lines, from `C 1` to `C 3`. The end is not included there either.

One line more: `range(2, 7)` or `range(1, 6)` in A. `1..5` or `0..4` in C. In B, `left -= 2` gives 10, 8, 6, 4, 2, and `left = 13` works too. `left = 11` is not enough: 11, 8, 5, 2 are still four lines.

**Part B.** The end of `aimee.py` becomes:

```python {file=aimee.py}
# Step 1 accepted empty notes, so the file may have empty lines.
count = 0
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        if line.strip() != "":
            count += 1

print("Notes so far:", count)
```

`line.strip()` also cuts off the end of line, because it counts as an empty character like the space. The addition is now indented once more, since it belongs to the `if`. With the example file from the text:

```console {os=all}
$ python3 aimee.py The telescope costs 240.
Noted: The telescope costs 240.
Notes so far: 8
```

**Part C.** One possible solution:

```python {file=forever.py}
count = 0
while True:
    count += 1
    print("Round", count)
```

In our test it had passed round 60,000 after half a second. With `while count < 5:` it stops after `Round 5`. The condition now contains a variable that changes in the loop, and always in the direction of the end.

</details>

### How to check your solution

- For part A, you have three written predictions with a number, a first and a last line, and next to them what really came.
- For part B, count the notes in `notes.txt` with your finger. Aimee must give the same number.
- Counter-check for part B: open `notes.txt` in the editor, add two empty lines at the end, save it, and store one more note. The number may rise only by 1. Try the old version with the same file, and it rises by 3.
- After part C, `>>>` or `$` is there again, and no program is still running.

If your number in part B is the number of empty lines, your condition is the wrong way round. If it is always 1, `count = 0` has slipped into the loop.

## Summary

- A variable is a name for a value. `=` stores, `==` compares.
- The type decides what an operator does with a value. `"240"` is a text until you convert it.
- `if`, `elif`, `else` and `match` choose what runs. Test them at the border.
- `for` goes through something that is there. `while` repeats as long as its condition is true, and it ends only if the loop itself changes something about that.
- Everything that comes from outside is text at first. Convert it, check it, then use it.
- Go and Rust use the same blocks. Their compilers find a confused type before the program starts, but not a loop without an end.

The next time the doorbell rings and you press Enter on nothing, Aimee says so, and the count does not move. The library card is in the desk drawer. The library opens again on Tuesday.

### Review questions

1. After `a = 5`, `b = a` and `a = a + 1`, what are the values of `a` and `b`?
2. Why does `input` followed by `price + 20` fail, and at what moment would Go have noticed it?
3. An AI wrote `if answer == "y" or "yes":`. What does the program do when the user answers `no`?
4. A program shows nothing and does not end. How do you stop it, and which two questions do you ask about its loop?
5. Why does Aimee cut off the spaces first and compare with `""` afterwards?

<details>
<summary>Answers</summary>

1. `a` is 6, `b` is 5. `b` received the value that `a` had at that moment.
2. `input` returns a string, and a string and a number cannot be added. Python notices it when it reaches the line, Go when it compiles, before the program exists.
3. The same as for `yes`. The right side of the `or` is a string that is not empty, and that counts as true. It should be `answer == "y" or answer == "yes"`.
4. With Ctrl and C. Which variable in the condition changes inside the loop, and does it always change in the right direction?
5. A note of nothing but spaces is not equal to `""`. It would pass the check and end up in the file as an empty line.

</details>

### New terms

stepwise refinement, value, variable, assignment, string, Boolean value, expression, operator, condition, loop, input and output. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee can count your notes, but it cannot show you the ones you are looking for, and each `line` is gone as soon as the next one arrives. And `saving.go` contains the same six lines twice, once to read the price and once for the monthly sum. Chapter @functions-and-lists solves both: with one name for many values, and with one name for many statements.

## Sources {-}

1. Niklaus Wirth: "Program Development by Stepwise Refinement", Communications of the ACM, volume 14, number 4, April 1971, <https://john.cs.olemiss.edu/~hcc/csci658/notes/localcopy/WirthStepwiseRefinement.pdf>
2. Python Language Reference, "Expressions", section "Operator precedence", <https://docs.python.org/3/reference/expressions.html>
3. Python documentation, "sys: System-specific parameters and functions", <https://docs.python.org/3/library/sys.html>
4. Python tutorial, "More Control Flow Tools", <https://docs.python.org/3/tutorial/controlflow.html>
5. Ada Lovelace: notes E and G to her translation of L. F. Menabrea, "Sketch of the Analytical Engine Invented by Charles Babbage", Scientific Memoirs, volume 3, 1843, <https://www.yorku.ca/pclassic/Lovelace/lovelace.htm>
6. Raúl Rojas: "The First Computer Program", 2023, <https://arxiv.org/pdf/2303.13740>
7. Thomas J. Misa: "Comment on: 'Was Ada Lovelace Actually the First Programmer?'", 2022, <https://arxiv.org/pdf/2402.00749>
8. Microsoft, PowerShell documentation, "about_Quoting_Rules", <https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_quoting_rules>
9. The Go Programming Language Specification, "For statements", <https://go.dev/ref/spec#For_statements>
10. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Variables and Mutability", <https://doc.rust-lang.org/book/ch03-01-variables-and-mutability.html>
11. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "The match Control Flow Construct", <https://doc.rust-lang.org/book/ch06-02-match.html>

The scene in the library, the telescope and all notes are invented.
