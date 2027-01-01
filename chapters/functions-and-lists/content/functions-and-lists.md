# Functions, lists and maps

**Learning goal:** After this chapter you can keep many values in lists and maps, and divide a program into functions with parameters and return values.

**Prerequisites:** chapter @building-blocks. You need your folder `aimee` with the finished `aimee.py`. Go and Rust are needed only in [the last section](#functions-lists-and-maps-in-go-and-rust), and Go in part D of the exercise.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8 and Rust 1.93.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## Twenty notes, one variable: why single values are not enough

The shelf has been leaning against the wall for three weeks. Today it goes up. The screws are here, the wall plugs are here, even the good mood is here. The drill is not.

You lent it to somebody. You know that you made a note of it, because after the last time you had sworn to do so. So you ask Aimee, and Aimee knows exactly one thing about your notes: there are twenty.

It has read all of them to find that out. Look at the loop at the end of `aimee.py`:

```python
    for line in file:
        if line.strip() != "":
            count += 1
```

There is one variable, `line`, for the whole file. Each round puts a new note into it, and the note before it is gone. After the loop, the number is left and a single line, the last one. Whoever wants to look for something, sort something or compare two notes has to keep them all. Twenty variables, `note1` to `note20`, would do that until you write the twenty-first note.

By the end of the chapter, Aimee will have four commands:

| Command | What it does |
|---|---|
| `python3 aimee.py add Buy milk` | stores a note, as before |
| `python3 aimee.py list` | shows all notes with a number |
| `python3 aimee.py find drill` | shows the notes that contain this word |
| `python3 aimee.py words` | shows the words that occur most often |

That takes two ways of keeping many values under one name, and one way of keeping many statements under one name. You will write `find` and `words` yourself, in the exercise.

So that your outputs look like the ones in the text, take our twenty notes. They are in the file `notes.txt` in the folder `functions-and-lists` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). Put your own notes aside first, then copy that file into your folder `aimee`:

```console {os=all}
$ mv notes.txt my-notes.txt
```

## Lists: many values in order

Start `python3` without a file name, as in [the last chapter](#chapter-building-blocks), and type:

```python
>>> tasks = ["shelf", "tomatoes", "soup"]
>>> len(tasks)
3
```

A **list** holds many values in a fixed order under one name. It is written in square brackets, with commas between the values. `len` you know already: it counts the characters of a string and the values of a list.

You get at a single value through its number. Predict what this prints:

```python
>>> tasks[1]
'tomatoes'
```

The number of a place in a list is called its **index**, and the count starts at 0. Think of the index as the distance from the beginning: the first value is 0 steps away, the second one is 1 step away. With three values, the last one has index 2, and index 3 does not exist:

```python
>>> tasks[3]
IndexError: list index out of range
```

This is the off-by-one error again, in the form in which you will meet it most often. The last value is `tasks[len(tasks) - 1]`. Because nobody likes to write that, Python counts from the end when the index is negative:

```python
>>> tasks[-1]
'soup'
```

That is convenient, and it has a price. If a calculation gives -1 by mistake, Python does not complain. It simply hands you the last value.

A piece of a list is written with a colon. `tasks[1:]` is everything from index 1 on, and `tasks[:2]` is everything before index 2. This also explains `sys.argv[1:]` from [the last chapter](#chapter-building-blocks): a list of words, without the first one, which is the name of the program.

### A list can change

```python
>>> tasks.append("cake tin")
>>> tasks[1] = "vet"
>>> tasks
['shelf', 'vet', 'soup', 'cake tin']
```

`append` adds a value at the end. An assignment to an index replaces the value in that place. Strings are different in this respect: `note.strip()` left `note` alone and gave you a new string, so you had to assign the result. Now predict what happens when somebody applies this habit to a list:

```python
>>> tasks = tasks.append("bins")
>>> tasks
```

Nothing is printed, and the list is lost. `append` changes the list itself and hands back nothing [1]. Python has a value for "nothing". It is called `None`, and the prompt does not show it. The assignment then stored this `None` under the name `tasks`. You will meet this mistake in your own programs, and the error message comes later, at a line that is innocent.

| Expression or statement | What it does |
|---|---|
| `[]` | an empty list |
| `tasks[0]` | the first value |
| `tasks[1:]` | a new list without the first value |
| `tasks.append("bins")` | adds a value at the end, changes the list |
| `"soup" in tasks` | asks whether the value is in the list, `True` or `False` |

## Looping through a list

A `for` loop goes through a list as it goes through a file, one value per round. In the other direction, a loop can build a list. That is what Aimee needs. Save this as `show.py`:

```python {file=show.py}
# Read all notes into a list, then show them.
notes = []
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        note = line.strip()
        if note != "":
            notes.append(note)
```

It is the pattern of the counter: start before the loop, change inside, use afterwards. Only the start is an empty list now, and "change" means `append`. After the loop, the file is closed, and all notes are still there.

To show them with numbers, you could count along in a variable of your own. Python has a tool for it:

```python {file=show.py}
for number, note in enumerate(notes, start=1):
    print(number, note)
```

`enumerate` delivers a pair per round, a number and a value, and the loop puts the two into two variables. Python calls such a fixed group of values a **tuple** and writes it in round brackets, as in `(1, "Buy milk")`. Without `start=1` it would begin with 0, as an index does [1]. People find a note number 0 strange, so the screen counts from 1.

```console {os=all}
$ python3 show.py
1 The bike lock code is in the blue folder.
2 The spare key is with the neighbors.
3 The dentist moved to Mill Street 4.
...
19 Drill bits are in the red tin.
20 Ask the art teacher about the Saturday course.
```

The three dots stand for the lines in between. Note 1 in this output is `notes[0]` in the program. Whenever numbers reach the screen, decide which of the two counts you mean.

### Looking for something

With all notes in a list, searching is a loop with a condition. Add this to the end of `show.py`:

```python
print("With drill:")
for note in notes:
    if "drill" in note:
        print(note)
```

Between two strings, `in` asks whether the left one occurs anywhere in the right one. Look at the twenty notes in the file, predict which of them will appear, and run it:

```console {os=all}
$ python3 show.py
...
With drill:
Lent the drill to Nora, and the long ladder too.
```

Nora has it. The shelf could go up now. But two things are wrong with this search. The note about the drill bits is missing, because it begins with a capital `D`. And if you replace `"drill"` with `"art"` in the condition, you get this:

```console {os=all}
$ python3 show.py
...
With drill:
Start the tomatoes on the windowsill in March.
Ask the art teacher about the Saturday course.
```

The first hit has nothing to do with art. It contains the word "Start". `in` compares characters and knows nothing about words. The same question to a list behaves differently:

```python
>>> "art" in "Start the tomatoes"
True
>>> "art" in ["start", "the", "tomatoes"]
False
```

In a string, `in` finds a part. In a list, it finds only a complete value. So the way out is to turn each note into a list of words first. Python can do the rough work:

```python
>>> "Drill bits are in the red tin.".split()
['Drill', 'bits', 'are', 'in', 'the', 'red', 'tin.']
```

`split` cuts at the spaces. The capital letter and the full stop are still attached, and we will get rid of them as soon as we have a good place for that work.

### A list from a list, in one line

Start with an empty list, go through another one, append what fits: you will write this loop so often that Python has a short form. At the prompt, with three notes:

```python
>>> notes = ["Buy milk", "Lent the drill to Nora", "The drill bits are gone"]
>>> hits = []
>>> for note in notes:
...     if "drill" in note:
...         hits.append(note)
...
>>> hits
['Lent the drill to Nora', 'The drill bits are gone']
```

The same in one line:

```python
>>> [note for note in notes if "drill" in note]
['Lent the drill to Nora', 'The drill bits are gone']
>>> [len(note) for note in notes]
[8, 22, 23]
```

A **list comprehension** builds a new list from the values of another one [1]. Read it from the middle: for each note in `notes`, if the condition is true, put what stands in front into the new list. The condition may be missing, as in the second example. Without the square brackets, as in `sum(len(note) for note in notes)`, it is a *generator expression*, which hands over one value after the other and never builds the list.

The price: there is room for one expression and nothing else, no `print` to see what happens, no second step. As soon as you have to read the line twice, write the loop. This chapter goes on with loops, because you can follow them with the pencil.

## Maps: find a value by its key

Who has the drill, who has the cake tin? In a list, you would have to go through the entries until the right one comes. What you really want is to look it up, as in a phone book: you know the name and want the number.

```python
>>> lent = {"drill": "Nora", "cake tin": "Sam"}
>>> lent["drill"]
'Nora'
```

A **map** finds a value by its key and not by its position. The **key** is what you look up, here `"drill"`, and the value is what you find there, here `"Nora"`. Python calls a map a *dictionary*, `dict` for short. Other languages say *hash map* or *associative array*. This book says map, as Go does.

You change a map with an assignment. If the key exists, its value is replaced. If it does not exist, the pair is added:

```python
>>> lent["tent"] = "Vera"
>>> lent["drill"] = "Sam"
>>> lent
{'drill': 'Sam', 'cake tin': 'Sam', 'tent': 'Vera'}
```

Nora is gone without a word. A key exists only once in a map, so a second drill needs a second key. A value may occur as often as it likes.

### When the key is not there

```python
>>> lent["ladder"]
KeyError: 'ladder'
```

A missing key is normal, since most things are not lent to anybody. You can ask first, or you can say what you want to get in that case:

```python
>>> "ladder" in lent
False
>>> lent.get("ladder", "nobody")
'nobody'
```

With a map, `in` looks only at the keys. `"Sam" in lent` is `False`, although Sam has half your household. That is no accident. A map is made for one direction, from the key to the value. For the other direction, you have to go through all pairs:

```python
for thing, person in lent.items():
    if person == "Sam":
        print(thing)
```

`items()` delivers a key and its value in each round. Python keeps the pairs in the order in which they were added [1]. You will see that not every language promises this.

### Counting with a map

A map can also remember a number for each key. Suppose friends help with the shelf and call out what they want to drink:

```python
orders = ["tea", "coffee", "tea", "tea"]
counts = {}
for name in orders:
    counts[name] = counts.get(name, 0) + 1
```

Read the last line from the right. Get the number that this drink has so far, or 0 if nobody has asked for it yet. Add 1. Store the result under the same key. Walk through it with the pencil:

| Round | `name` | `counts` afterwards |
|---|---|---|
| before the loop | | `{}` |
| 1 | `"tea"` | `{"tea": 1}` |
| 2 | `"coffee"` | `{"tea": 1, "coffee": 1}` |
| 3 | `"tea"` | `{"tea": 2, "coffee": 1}` |
| 4 | `"tea"` | `{"tea": 3, "coffee": 1}` |

You did not have to know beforehand which drinks there are. With one variable per drink, the first person who asks for apple juice would have forced you to change the program.

| The question is | Take |
|---|---|
| "What comes in which order?", "Give me all of them" | a list |
| "What belongs to this name?", "How many of each?" | a map |

How a map finds a key without searching through everything is explained in chapter @data-structures. Until then, it is a tool that works.

## Functions: parameters and return values

You have been using functions since [the first chapter](#chapter-first-program): `print` and `input` are functions, and so is `len`. A function that belongs to a value and is called with a dot behind it, such as `note.strip()` or `tasks.append("bins")`, is a **method**. Now you write your own functions. In a list on the screen, long notes are a nuisance, so let us cut them off. Save this as `shorten.py`:

```python {file=shorten.py}
def shorten(text, length):
    if len(text) <= length:
        return text
    return text[:length - 3] + "..."


note = "The soup needs less salt and more time."
short = shorten(note, 16)
print(short)
print(shorten("Buy milk", 16))
```

```console {os=all}
$ python3 shorten.py
The soup need...
Buy milk
```

A **function** is a part of a program that has a name and does one task. `def` defines it: the name, the names of what it needs, and the indented lines that do the work. While Python reads the definition, none of these lines runs. They run only at a *call*, that is, where the name stands with brackets, as in `shorten(note, 16)`.

`text` and `length` are **parameters**: names for values that the caller hands over. The values themselves, here the note and the 16, are called *arguments*. They are assigned in order, the first one to `text`, the second one to `length`. In the next call the same parameters get other values. You cut a string like a list, so `text[:length - 3]` leaves room for the three dots.

`return` ends the function and hands a value back. This is the **return value**. It takes the place of the call, as if you had written it there yourself. So a call may stand wherever a value may stand: on the right side of an assignment, or inside another call, as in the last line.

![Two columns. On the left, the main program reaches the line short = shorten(note, 16) and waits. An arrow leads to the function on the right and hands over two values, which are called text and length there. After return, a second arrow leads back to the same line with a value. Then the main program goes on with print.](../images/function-call.svg)
*Figure: A call jumps away and comes back to the same place, with a value. In the program text, the lines only stand below each other.*

The second `return` needs no `else`. If the first one was reached, the function is over, and the last line never runs.

Test it at the border, as with every condition. `"Buy milk"` has 8 characters. What do `shorten("Buy milk", 8)` and `shorten("Buy milk", 7)` give? Write it down first. The answers are `Buy milk` and `Buy ...`.

### Returning is not printing

These two are confused so often that you should do it once on purpose. Save this as `printing.py`. The function prints where `shorten` returned:

```python
def shorten(text, length):
    if len(text) <= length:
        print(text)
    else:
        print(text[:length - 3] + "...")


short = shorten("The soup needs less salt and more time.", 16)
print("Result:", short)
```

```console {os=all}
$ python3 printing.py
The soup need...
Result: None
```

It looks fine for one line. But the caller got `None`, because a function without `return` hands back nothing [2]. The text went to the screen, and from there no program can get it back. You could not store it, compare it or join it to something else.

> **Remember:** `print` is for people, `return` is for the program. A function that calculates something returns it and lets the caller decide what to do with it.

### Aimee in functions

Now back to Aimee. Its program does three things one after the other: take a note, store it, count all notes. Two of them will be needed in several commands, so they become functions. Start with your `aimee.py` from chapter @building-blocks, and write it anew. The loop from `show.py` moves into the first function:

```python {file=aimee.py}
def read_notes():
    # Step 1 accepted empty notes, so the file may have empty lines.
    notes = []
    with open("notes.txt", encoding="utf-8") as file:
        for line in file:
            note = line.strip()
            if note != "":
                notes.append(note)
    return notes
```

This function has no parameters, and the brackets are still needed, in the definition and in the call. `return notes` hands over the whole list. Mind its indentation: one step to the right, below `with`. If it slips into the loop, the function ends after the first line of the file.

The second function gets the note and stores it. You know every line of it:

```python
def add_note(text):
    note = text.strip()
    if note == "":
        sys.exit("A note needs some text. Nothing was saved.")

    # "a" means append: add at the end, keep what is there.
    with open("notes.txt", "a", encoding="utf-8") as file:
        file.write(note + "\n")
    return note
```

The check for the empty note is now *inside* the function that writes. In a program with one way to the file, that makes no difference. As soon as there are two, nobody can forget it, because there is no way past it.

With `import sys` at the top, and these lines at the end, not indented, the program is complete again:

```python
print("Noted:", add_note(" ".join(sys.argv[1:])))
print("Notes so far:", len(read_notes()))
```

`" ".join(...)` is the opposite of `split`. It makes one string from a list and puts a space between the parts. It replaces the loop that hung one word onto the other.

```console {os=all}
$ python3 aimee.py Sharpen the kitchen knife.
Noted: Sharpen the kitchen knife.
Notes so far: 21
```

Counting has become `len(read_notes())`: read them all, and say how many there are. You can understand the last two lines without knowing how the notes are stored. If they move from a text file into a folder one day, and they will, only the two functions change.

That is the main reason for functions. You also save lines, but that matters less. A function is a piece you can finish, test and then forget about. It is also the smallest piece you can order from an AI: "write a function that gets this and returns that" is a request whose result you can check in a minute. "Write me a program for my notes" is not.

### Functions that use functions

We still need whole words, without capitals and full stops. The word in the note has to be cleaned, and so does the word you are searching for. If the two places differ a little, Aimee will miss notes, and it will do so without a message. So the cleaning belongs in one place:

```python
def clean_word(word):
    return word.strip(".,:;!?").lower()
```

`strip` can also cut off other characters than spaces, if you name them, and it still cuts only at the two ends. `lower` turns capital letters into small ones. The next function uses this one for each part of a text:

```python {file=aimee.py}
def split_words(text):
    words = []
    for part in text.split():
        word = clean_word(part)
        if word != "":
            words.append(word)
    return words
```

Put both functions between `add_note` and the last two lines. The condition is there because of texts such as `Really ?!`, where nothing is left of the second part after cleaning.

## Scope: where a name is valid

In `read_notes` there is a variable `note`, and in `add_note` there is one too. Do they get in each other's way? Try it with the smallest possible program. Save it as `scope.py`, and predict the number:

```python {file=scope.py}
total = 1


def change():
    total = 2


change()
print(total)
```

```console {os=all}
$ python3 scope.py
1
```

The **scope** of a name is the part of the program in which it is valid. A variable that gets its value inside a function is *local*: it comes into being at the call, belongs to this call only, and disappears at the end. The `total` inside `change` is a different variable from the one outside. They have the same name, like two people called Sam in two different families.

This is good news. When you write `read_notes`, you do not have to know which names are used in the rest of the program. Otherwise, a program of a thousand lines would need a thousand different names, and an AI that writes you a function would have to know them all.

The other direction follows from it. Add `print(text)` as the last line of `shorten.py`:

```console {os=all}
$ python3 shorten.py
The soup need...
Buy milk
Traceback (most recent call last):
  File "/home/you/aimee/shorten.py", line 11, in <module>
    print(text)
          ^^^^
NameError: name 'text' is not defined. Did you mean: 'next'?
```

`text` existed only during the calls. (The suggestion is a guess by similar spelling, and a wrong one.) Take the line out again, because you will need `shorten.py` in chapter @ai-as-tutor.

### Looking out, but not reaching out

A function may *read* a variable from outside if it has none of its own with this name. Such a variable is *global*, valid in the whole file. The trouble begins when a function does both. In `scope.py`, change the line in the function to `total = total + 1`:

```console {os=all}
$ python3 scope.py
...
UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
```

Python decides for the whole function: there is an assignment to `total` in it, so `total` is local everywhere in it [3]. The right side then asks for the local variable, which has no value yet.

There is a word that switches this off, `global`. You will hardly ever need it. A function that secretly changes something outside is hard to test and full of surprises. Let values in through parameters and out through `return`:

```python
def add_one(number):
    return number + 1


total = add_one(total)
```

Now you can see at the call what goes in and what changes.

> **Careful:** A list that you hand over is not copied. If the function calls `append` on its parameter, the list of the caller grows too. That fits the behavior of `append` you have seen, but it surprises everybody once. What is behind it is shown in chapter @memory. Until then: a function that gets a list builds a new one, as `split_words` does, or says in its name that it changes the old one.

Names that Python brings along, such as `list` or `len`, can be covered up in the same way. After `list = ["shelf"]`, the name `list` no longer means what [the next section](#recursion-a-function-that-calls-itself) needs. Call it `tasks`, or whatever is in it.

## Recursion: a function that calls itself

The drill bits were not in the red tin. You climb up to the attic. There are the skis, a box and a tent. In the box there are cups, plates and another box, and in that one there are spoons. How many things are up there, if boxes do not count?

A list may contain lists, so the attic can be written down:

```python {file=boxes.py}
# A box is a list. What lies in it is a thing or another box.
attic = ["skis", ["cups", "plates", ["spoons"]], "tent"]
```

`len(attic)` is 3 and does not help. A loop inside a loop opens the first box but not the one within it. For each level you would need one more loop, and you do not know how many levels there are.

Describe the task in words: *to count the things in a box, go through it. A thing counts as 1. For a box, count the things in it.* The last sentence refers to the task itself, and you can write it like that:

```python {file=boxes.py}
def count_things(box):
    things = 0
    for item in box:
        if isinstance(item, list):
            things += count_things(item)
        else:
            things += 1
    return things


print(count_things(attic))
```

`isinstance(item, list)` asks whether a value has a certain type, here whether the item is a list. If it is, the function calls itself. This is **recursion**. It gives 5.

It works because of [the last section](#scope-where-a-name-is-valid): every call has its own variables. When `count_things` starts on the inner box, the outer call waits, with its own `things` and its own place in the loop.

![Three nested boxes. The smallest one holds spoons and reports 1. The middle one holds cups, plates and the smallest box and reports 1 + 1 + 1 = 3. The attic holds skis, the middle box and a tent and gets 1 + 3 + 1 = 5.](../images/boxes.svg)
*Figure: Every box does the same work and reports one number to the box around it. The smallest one is the first to finish.*

### Every recursion needs an end

Where does it stop? At a box without a box in it. There the function does not call itself, and the results travel back outward. That is only so because each call gets something *smaller*, `item` and not `box`. Mix up these two in the line with the call, and predict what happens:

```console {os=all}
$ python3 boxes.py
...
  [Previous line repeated 996 more times]
RecursionError: maximum recursion depth exceeded
```

The function opens the same box again and again. This is an endless loop made of calls. Unlike the loop, it is stopped: every waiting call takes up memory, so Python sets a limit [4]. Ask for it with `sys.getrecursionlimit()`. Here it was 1000. Raising it helps only somebody whose boxes really are that deep. With an endless recursion, it just takes longer.

So the two questions about a loop have relatives. In which case does the function *not* call itself? And does every call bring it closer to that case?

For a plain list, take a loop. It is easier to follow, and it has no such limit. Recursion fits where the data itself is nested: folders in folders, replies to replies, brackets in brackets. Aimee will meet the brackets in part II, when it gets a query language.

## Standard library: use what is already there

`clean_word` has a list of characters that somebody made up from memory. It lacks the brackets, the quotation marks and the dash, among others. You could go on collecting. Or you could assume that you are not the first person with this problem:

```python
>>> import string
>>> string.punctuation
'!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
```

The **standard library** is the collection of functions and other tools that comes with a language. It is installed together with it, but most of it has to be fetched with `import` before you can use it. After that, the name of the library part, a dot and the name of the tool lead to it. You know the pattern from `sys.argv`. (The two `\` before `'` and `\` belong to the way Python shows a string, not to the string.)

Replace the characters in `clean_word`, and write `import string` at the top of `aimee.py`, above `import sys`:

```python {file=aimee.py}
def clean_word(word):
    return word.strip(string.punctuation).lower()
```

The other function did not have to change, because the cleaning is in one place. Read the fine print too: the list contains only the punctuation of ASCII, a small old set of characters [5]. Curly quotation marks and the long dash are missing. And the programming languages C++ and C# both turn into `c` now. For notes about shelves and soup, that will do.

### Finding out whether it exists

How do you find something whose name you do not know? The table of contents of the library is long, and reading it once is time well spent [6]. An AI is good at this as well: "Is there something in Python's standard library that shortens a text to a certain length?" Yes, there is:

```python
>>> import textwrap
>>> textwrap.shorten("The soup needs less salt and more time.", width=16, placeholder="...")
'The soup...'
```

`width=16` hands over an argument by its name, so the reader of the line knows what the 16 is for. `encoding="utf-8"` was the same thing.

So `shorten` was work for nothing? Almost. The result is not the same: `textwrap.shorten` cuts only between words. If the first word is too long already, only the three dots are left. Neither behavior is wrong. You have to know which one you get, and that takes two minutes with the manual [7] and the prompt.

The two minutes are also the check on the AI. A function name that sounds right does not have to exist:

```python
>>> textwrap.truncate("The soup needs less salt.", 16)
AttributeError: module 'textwrap' has no attribute 'truncate'
```

Your own functions can take arguments by name too, as `textwrap.shorten` does with `width`, and they can make an argument optional. With `def shorten(text, length=16):`, the call `shorten(note)` cuts at 16, and `shorten(note, length=30)` at 30. The 16 is a *default*. Python works it out once, when it reads the definition, and not at each call. For a number that makes no difference. A list as a default is a trap:

```python
>>> def collect(note, hits=[]):
...     hits.append(note)
...     return hits
...
>>> collect("Buy milk")
['Buy milk']
>>> collect("Sell skis")
['Buy milk', 'Sell skis']
```

Both calls got the same list, and it remembers. Write `hits=None` instead, and make the new list inside the function [3]:

```python
def collect(note, hits=None):
    if hits is None:      # nobody handed over a list
        hits = []
    hits.append(note)
    return hits
```

One more tool you will need in the exercise. `Counter` is a map made for counting, and it can say what occurs most often [8]:

```python
>>> from collections import Counter
>>> Counter({"tea": 3, "coffee": 1, "water": 2}).most_common(2)
[('tea', 3), ('water', 2)]
```

`from ... import ...` fetches a single name, which you then use without the dot. The result is a list of tuples, and a `for` with two variables goes through it as with `items()`.

### Your own files can be imported too

Python also imports files of your own. It looks first in the folder of the program and only then in the standard library [9]. Two things follow. The bad one: if you save an experiment as `string.py` in your folder, `import string` fetches that file, and Aimee breaks at a line you never touched. So do not name a file after a part of the library you use.

The good one: you can try out Aimee's functions at the prompt. But an import runs the whole file, and at the moment that would run the two lines at the end as well. For that, there is a fixed phrase. It belongs at the very end of a program:

```python {file=aimee.py}
if __name__ == "__main__":
    main()
```

`__name__` is a variable that Python sets itself. It is `"__main__"` if the file was started directly, and the name of the file if it was imported [9]. So the function `main` runs only when somebody starts Aimee. Now all it needs is a function `main`.

## Checking input before you use it

`main` decides which command to carry out. It is also the place where something from outside comes in: the words on the command line, which can be anything. [The last chapter](#chapter-building-blocks) ended with the rule to decide what you accept and to refuse the rest. Here is what that looks like for a program with commands. The two old lines at the end go away, and this comes in front of the fixed phrase:

```python {file=aimee.py}
def main():
    match sys.argv[1:]:
        case ["add", *words]:
            if len(words) == 0:
                text = input("What should I remember? ")
            else:
                text = " ".join(words)
            print("Noted:", add_note(text))
            print("Notes so far:", len(read_notes()))

        case ["list"]:
            for number, note in enumerate(read_notes(), start=1):
                print(number, note)
```

`match` can compare whole lists [2]. `["list"]` fits a list with exactly this one word. `["add", *words]` fits a list that begins with `"add"`, and `words` gets all the rest as a list, which may be empty. If it is, Aimee asks, as before. This is still useful for notes with a `'` or a `$` in them.

The last case catches everything else:

```python {file=aimee.py}
        case _:
            sys.exit(USAGE)
```

`USAGE` is a text that stands at the top of the file, below the imports:

```python {file=aimee.py}
USAGE = "Aimee knows these commands: add TEXT..., list, find WORD, words"
```

Capital letters are a custom among Python programmers for a value that never changes. The message already promises two commands that you will write soon.

Predict all three answers:

```console {os=all}
$ python3 aimee.py list all
Aimee knows these commands: add TEXT..., list, find WORD, words
$ python3 aimee.py lsit
Aimee knows these commands: add TEXT..., list, find WORD, words
$ python3 aimee.py add Soup: more salt after all.
Noted: Soup: more salt after all.
Notes so far: 22
```

Notice how the program is built: it names what is *allowed*, and the rest falls through to the last case. The other way round, you would list what is forbidden: no typing errors, no surplus words, no empty command. Such a list is never complete. The person who wrote it thought of ten cases, and the eleventh gets in.

The old way, `python3 aimee.py Buy milk`, now gives the same message. This is a price: the notes got a command in front of them, and your fingers have to learn it.

### Repair or refuse

One hole is still open from [the last chapter](#chapter-building-blocks). On Linux and macOS, the command line accepts a line break between quotes, and then one note becomes two lines in the file, which Aimee takes for two notes. Close it in `add_note`, with a new line for `note`:

```python {file=aimee.py}
def add_note(text):
    # One line of the file is one note, so a line break becomes a space.
    note = " ".join(text.split())
```

`split` cuts at every kind of space, and a line break counts as one. `join` puts the parts together again with single spaces. Try it, with Enter after `Eggs`. The `>` in the second line comes from the command line:

```console {os="Linux, macOS"}
$ python3 aimee.py add "Eggs
> and flour"
Noted: Eggs and flour
Notes so far: 23
```

Why is the line break repaired, but the empty note refused? Because with the line break, there is no doubt what you meant, and you see the result in `Noted:`. With an empty note, any repair would be an invention. If you have to guess, refuse and say why.

This hole was small. Its big relatives work in the same way: a program puts foreign text into a place where certain characters have a meaning, here the line break, and does not think of that. What strangers do with it in a web application is the subject of the chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book.

Something else is not caught yet. If `notes.txt` does not exist, `list` ends with a `FileNotFoundError`. That is for chapter @files-and-errors.

## Functions, lists and maps in Go and Rust

Back to the drinks. The programs `drinks.py`, `drinks.go` and `drinks.rs` in the folder `functions-and-lists` of the repository have the same function `count`, get the same four orders and ask for three drinks. All three print this:

```console {os=all}
$ go run drinks.go
tea 3
coffee 1
juice 0
```

The function in Go:

```go {file=drinks.go}
func count(names []string) map[string]int {
	counts := map[string]int{}
	for _, name := range names {
		counts[name]++
	}
	return counts
}
```

The first line says more than in Python. `names` is a `[]string`, a list of strings. Go calls its lists *slices*. Behind the brackets stands what comes back: a `map[string]int`, a map from strings to whole numbers. The loop delivers the index and the value, and the `_` throws the index away.

`counts[name]++` does without a `get`. For a missing key, Go hands you the zero of the value's type, so 0 for a number and `""` for a string [10]. For counting, this is ideal. In the map of lent things, it would be a trap: `lent["ladder"]` gives an empty name and no error.

Now Rust:

```rust {file=drinks.rs}
fn count(names: &[&str]) -> HashMap<String, i32> {
    let mut counts = HashMap::new();
    for name in names {
        let number = counts.entry(name.to_string()).or_insert(0);
        *number += 1;
    }
    counts
}
```

The first line has the same content: a list of strings goes in, a map from strings to whole numbers comes out. The first line in the loop finds the entry for this name and inserts 0 if there is none [11]. It hands back the place of the number in the map, and `*number += 1` adds 1 to what lies there. The last line has no semicolon, and that makes it the return value. What the `&` and the `*` mean is part of chapter @memory.

When reading a map, Rust goes a third way:

```rust {file=drinks.rs}
        match counts.get(name) {
            Some(number) => println!("{name} {number}"),
            None => println!("{name} 0"),
        }
```

`get` returns either `Some` with the value in it or `None`. Delete the line with `None`, and there is no program: `non-exhaustive patterns: None not covered`. What if the key is missing? Python raises this question when it happens, Go never, and Rust before the first start.

### What fixed types change

Put a number among the orders, `"tea", "coffee", "tea", 4`. Python counts it as a drink called 4. Go and Rust refuse:

```console {os=all}
$ go run drinks.go
# command-line-arguments
./drinks.go:14:45: cannot use 4 (untyped int constant) as string value in array or slice literal
```

In Go and Rust, all values of a list have the same type [12]. That is why the attic with things *and* boxes cannot be written there as a simple list. You would first have to describe a type that says "a thing or a box". That is more work, and afterwards everybody can read what may be in the attic.

The first line of a function becomes a promise too. If you hand over a single string where a list is expected, or if `return` is missing, the program is not built. In Python, a forgotten `return` gives you a `None` that is passed on until some other line fails because of it. For code from an AI, this first line is where to begin reading, in every language: what goes in, what comes out? In Go and Rust, the compiler has checked the types in the answer. In Python, you have only the names.

| | Python | Go | Rust |
|---|---|---|---|
| Empty list | `[]` | `[]string{}` | `Vec::new()` |
| Add at the end | `tasks.append("bins")` | `tasks = append(tasks, "bins")` | `tasks.push("bins")` |
| Index too large | stops with an error | stops with an error | stops with an error |
| Missing key | `KeyError`, or `get` with a substitute | zero of the type | `None`, which you have to deal with |
| Order when looping through a map | as added | not defined [13] | not defined [11] |
| Name inside `if` or `for` | valid until the function ends | valid only in the block | valid only in the block |

Note the second row. In Go, the result of `append` has to be assigned, exactly what destroys the list in Python. Whoever moves between languages carries habits along, and so does an AI that has read all of them.

The row about the order is a trap for tests. A Go program that loops through a map can show another order at every run, so a comparison with yesterday's output fails although nothing is wrong. If the order matters, sort the keys first.

## Exercise: find the drill

You write the two missing commands, and one of the functions a second time in Go. Before you start, make sure that `notes.txt` holds the twenty notes from the repository, so that your numbers match. Copy it again if you have added notes.

### Part A: predict four outputs (10 minutes)

Write down what the last line of each piece shows at the prompt, a value, nothing or an error. Then try it.

```python
>>> names = ["Nora", "Sam", "Vera"]
>>> names[len(names)]
```

```python
>>> counts = {"tea": 1}
>>> counts["Tea"] = 5
>>> len(counts)
```

For the next two, press Enter on an empty line to end the indented part. Python shows `...` in between:

```python
>>> def double(number):
...     number * 2
...
>>> double(4)
```

```python
>>> words = []
>>> for word in ["a", "b", "c"]:
...     words = [word]
...
>>> words
```

### Part B: the command find (30 minutes)

1. Write a function `find(notes, word)`. It gets a list of notes and a word, and it returns a list of the notes that contain this word as a whole word. Capital letters make no difference. It prints nothing and reads no file.
2. Try it at the prompt with notes you made up, one call that must find something and one that must not:

   ```python
   >>> from aimee import find
   >>> find(["Start the car", "Buy ART supplies!"], "art")
   ```

3. Add a `case` for `find WORD` to `main`. It prints the hits, and below them `Found:` and their number.
4. What does Aimee answer to `python3 aimee.py find "the drill"`? Is that answer true, and does it help? Decide what `find` accepts, and refuse the rest.

### Part C: the command words (20 minutes)

1. Write a function `count_words(notes)` that returns a map from each word to the number of times it occurs in all notes. Do it with a map of your own, not with `Counter`.
2. Add a `case` for `words` that prints the ten most frequent words, each with its number in front. `Counter` may help you here.
3. Before you run it: which word will win?

### Part D: the counting function in Go (20 minutes)

Copy `count.go` and `count_test.go` from the folder `functions-and-lists` of the repository. In `count.go`, the function `countWords` is there, but its loops are missing. `count_test.go` is a program that calls your function and compares the result. How to write one is a subject of chapter @first-tests. Here you only need its answer:

```console {os=all}
$ go test count.go count_test.go
--- FAIL: TestCountWords (0.00s)
    count_test.go:12: 
        got  map[]
        want map[and:1 milk:1 no:1 tea:3]
...
```

Write the two loops, and run the test until it says `ok`. You know nearly everything from `drinks.go`. Three pieces are new:

| Python | Go |
|---|---|
| `text.split()` | `strings.Fields(text)` |
| `word = clean_word(part)` | `word := cleanWord(part)`, which is already in the file |
| `if word != "":` | `if word != "" {`, and a `}` at the end |

Do not look into `count_solution.go`, which is in the repository too, before your test passes.

<details>
<summary>Hints for the solution</summary>

**Part A.** An `IndexError`, because the last index is 2. Then `2`, because `"tea"` and `"Tea"` are two keys. `double(4)` shows nothing: the product is calculated and thrown away, and without `return` the call gives `None`. The last one shows `['c']`, because each round makes a new list and forgets the old one. With `words.append(word)` it would be all three.

**Part B.** One possible solution:

```python {file=aimee.py}
def find(notes, word):
    wanted = clean_word(word)
    hits = []
    for note in notes:
        if wanted in split_words(note):
            hits.append(note)
    return hits
```

`wanted in split_words(note)` asks a list, so only whole words count. If yours finds "Start" too, you asked the string. If it returns only the first hit or none at all, look at the indentation of `return`.

The `case` stands before `case _`, otherwise it never gets its turn:

```python {file=aimee.py}
        case ["find", word]:
            # Accept exactly one word, also when there are quotes around several.
            if len(split_words(word)) != 1:
                sys.exit("I can look for one word at a time.")
            hits = find(read_notes(), word)
            for note in hits:
                print(note)
            print("Found:", len(hits))
```

Without the check, `find "the drill"` answers `Found: 0`. That is true, since no single word is called "the drill", and it is still misleading, because the drill is there twice. The check asks for exactly one word, and so it also refuses `find ""` and `find "?"`.

**Part C.** A loop inside a loop, over the notes and over the words of each note. The counting line is the one with the drinks:

```python {file=aimee.py}
def count_words(notes):
    counts = {}
    for note in notes:
        for word in split_words(note):
            counts[word] = counts.get(word, 0) + 1
    return counts
```

`Counter` accepts a finished map and sorts it for you. The import goes to the top, below the other two:

```python {file=aimee.py}
        case ["words"]:
            counts = Counter(count_words(read_notes()))
            for word, count in counts.most_common(10):
                print(count, word)
```

`Counter` could have done the counting as well. It takes a list and counts what is in it. Now you know what it does inside.

**Part D.** The same two loops as in Python. The `_` throws the index away:

```go {file=count_solution.go}
	for _, note := range notes {
		for _, part := range strings.Fields(note) {
			word := cleanWord(part)
			if word != "" {
				counts[word]++
			}
		}
	}
```

If the compiler says `declared and not used`, you have made a variable and never read it. Go does not build such a program.

</details>

### How to check your solution

With the twenty notes, `find` gives:

```console {os=all}
$ python3 aimee.py find Drill
Lent the drill to Nora, and the long ladder too.
Drill bits are in the red tin.
Found: 2
$ python3 aimee.py find art
Ask the art teacher about the Saturday course.
Found: 1
```

- Counter-check: `find banana` must say `Found: 0`, and `find the drill` without quotes must show the list of commands. A search that always finds something is as useless as one that never does.
- `words` begins with `26 the` and `6 in`. Do not believe these numbers either. Search for `in` in `notes.txt` with your editor. It finds 12 places, for example in "windowsill", unless you tell it to look for whole words only. Then 6 are left. It is the problem of "art" and "Start" once more.
- In part D, the test says `ok`. Counter-check: take out the `if`, and it must complain about an empty word, because of the `?!` in its second note.
- Bring back your own notes with `mv my-notes.txt notes.txt`, and look for something in them. Count the hits by eye.

## Summary

- A list keeps many values in order. The index starts at 0, so the last one is `len - 1`. A list comprehension makes a new list from an old one in one line.
- A map finds a value by its key. Decide what happens when the key is missing.
- A function gets values through parameters and hands back a value with `return`. Printing is something else.
- Names inside a function are valid only there. That is why you can write a function without knowing the rest of the program.
- A recursion needs a case in which it does not call itself, and every call has to bring it closer.
- Look in the standard library before you write something, and try out what you find there.
- List what you accept, and refuse the rest. Repair an input only if there is no doubt what was meant.

The drill is with Nora, the bits are in the red tin after all, under the cake forks, and the shelf hangs. Slightly crooked. No program in this book will help with that.

### Review questions

1. `notes` has 20 entries. Which index does the last one have, and what does `notes[-1]` give?
2. A program contains `notes = notes.append("Buy milk")`. What is in `notes` afterwards?
3. When do you take a map, and what does `counts.get(word, 0)` do in one?
4. An AI has written you a function that prints its result. Why might you ask for a `return` instead?
5. Two functions both use a variable `count`. Can one of them damage the count of the other?
6. Which two questions do you ask about a function that calls itself?

<details>
<summary>Answers</summary>

1. Index 19, because the first one has 0. `notes[-1]` gives the same entry.
2. `None`. `append` changes the list and returns nothing, and the assignment stores this nothing under the name.
3. When you want to find something by a name or another key, or count how many there are of each. The call gives the number stored under `word`, or 0 if the key does not exist yet.
4. A printed result is only on the screen. A returned one can be stored, compared, tested and also printed.
5. No. Both variables are local and belong to their own function. It would be different with a variable outside that both change with `global`.
6. In which case does it not call itself, and does every call bring it closer to that case?

</details>

### New terms

list, index, tuple, list comprehension, map, key, function, method, parameter, return value, scope, recursion, standard library. Short explanations are in the glossary (chapter @glossary).

### What comes next

Your most frequent word is probably "the", which says little about your life. More about ranking words comes later. You can now read a function in three languages and say what goes in and what comes out. How much of that carries over to a language that you have never seen? More than you may think, and chapter @reading-code begins with a proof.

## Sources {-}

1. Python tutorial, "Data Structures", <https://docs.python.org/3/tutorial/datastructures.html>
2. Python tutorial, "More Control Flow Tools", <https://docs.python.org/3/tutorial/controlflow.html>
3. Python documentation, "Programming FAQ", "What are the rules for local and global variables in Python?" and "Why are default values shared between objects?", <https://docs.python.org/3/faq/programming.html>
4. Python documentation, "sys: System-specific parameters and functions", <https://docs.python.org/3/library/sys.html>
5. Python documentation, "string: Common string operations", <https://docs.python.org/3/library/string.html>
6. Python documentation, "The Python Standard Library", <https://docs.python.org/3/library/index.html>
7. Python documentation, "textwrap: Text wrapping and filling", <https://docs.python.org/3/library/textwrap.html>
8. Python documentation, "collections: Container datatypes", <https://docs.python.org/3/library/collections.html>
9. Python tutorial, "Modules", <https://docs.python.org/3/tutorial/modules.html>
10. Andrew Gerrand: "Go maps in action", The Go Blog, <https://go.dev/blog/maps>
11. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Storing Keys with Associated Values in Hash Maps", <https://doc.rust-lang.org/book/ch08-03-hash-maps.html>
12. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Storing Lists of Values with Vectors", <https://doc.rust-lang.org/book/ch08-01-vectors.html>
13. The Go Programming Language Specification, "For statements", <https://go.dev/ref/spec#For_statements>

The shelf, Nora, Sam, Vera and all notes are invented.
