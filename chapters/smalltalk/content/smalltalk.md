# Guest: Smalltalk, the living system

**Learning goal:** After this chapter you can develop a small program test-first in Pharo and explain how an image differs from source files.

**Prerequisites:** chapters @styles, @first-tests, @versions and @source-to-machine, and the folder `collection` with the invented notes. You install Pharo at the start. Python is needed for one comparison.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Pharo 14.0 (image of 22 December 2026, virtual machine 12.0.8-beta) and Python 3.14.4. The windows were operated on a virtual screen. The two screenshots come from there and use the light theme, while Pharo starts with a dark one. On 1 January 2027, the programs also passed their tests on macOS and Windows, without the windows. Nobody has followed the steps there by hand. Loading a package from Git into a fresh image was not tried out; what is said about it comes from the manual. State: December 2026.

## A program that never stops

A village fair in October, and the pumpkin contest is on. Philippa sits at the scales with a laptop and a small Python program written the evening before. It asks for a weight, adds it to a list, and asks for the next one. Forty-one pumpkins are in the list. Number forty-two needs three people to carry it, and the needle goes past the end of the scale. Philippa types what the referee calls out: `over 150`.

`ValueError`. The program ends, and forty-one weights end with it. The repair takes a minute, because it is one line. Then Philippa stands up and asks whether everybody could please bring their pumpkins back.

Nothing about this is unusual. In every language of this book so far, a program starts, works and ends, and you can change it only while it is not running. To repair one line, the program had to die, and everything it knew died with it.

Smalltalk does it another way. There, the program would have stopped at pumpkin forty-two and stayed. Philippa would have repaired the line while the forty-one weights lay beside it, and clicked "Proceed". You will do exactly that in this chapter. You see at once what a change does, and no colleague could tell you faster. The second half of the chapter has a habit to take home: a small test, written first. It is also the clearest request that you can hand to an AI.

Smalltalk, the second guest of this book, was made in the 1970s at a research center of Xerox in Palo Alto. Alan Kay had the idea. Kay writes that it "always belonged more to the people who make it work and got it out the door, especially Dan Ingalls and Adele Goldberg" [1]. Ingalls built one version after another. Goldberg found ways to teach the language to children, and later led the documentation and the release that carried Smalltalk out of the laboratory [1].

### Install Pharo

We use Pharo, a Smalltalk of today that is free. Version 14 came out on 26 October 2026 [2].

**Linux:** Pharo consists of two archives, an image and a virtual machine. What these are, [the next sections](#everything-is-an-object-everything-is-a-message) explain. Make a folder beside `aimee`. If `unzip` is missing, install it with `sudo apt install unzip`:

```console {os=Linux}
$ mkdir ~/pharo
$ cd ~/pharo
$ curl -O https://files.pharo.org/get-files/140/pharoImage-x86_64.zip
$ curl -O https://files.pharo.org/get-files/140/pharo-vm-Linux-x86_64-stable.zip
$ unzip pharoImage-x86_64.zip
$ unzip pharo-vm-Linux-x86_64-stable.zip -d vm
$ mv *.image Pharo.image
$ mv *.changes Pharo.changes
$ vm/pharo Pharo.image
```

The server shows no checksums beside these files. You trust the encrypted connection to pharo.org and nothing more.

**macOS:** Take the Pharo Launcher from pharo.org/download. It fetches images and the fitting virtual machine for you, and starts them [3].

**Windows:** The Pharo Launcher exists for Windows as well [3].

A window opens, and in it is a small world with a menu of its own. Close the welcome page and choose "Browse", then "Playground". This is where you talk to the system.

## Everything is an object, everything is a message

Type a line into the Playground, leave the cursor in it, and press Ctrl and P, for "print it". On macOS, use Cmd in place of Ctrl throughout. The answer appears behind the line. Here it stands in double quotes, because they mark a comment in Smalltalk. Predict all of them, above all the second:

```smalltalk
3 + 4.                   "7"
3 + 4 * 10.              "70"
3 + (4 * 10).            "43"
7 class.                 "SmallInteger"
100 factorial class.     "LargePositiveInteger"
nil class.               "UndefinedObject"
```

70 is no mistake. `3 + 4` means: send the object 3 the message `+`, with the object 4. The 3 answers with 7. Then the 7 receives the message `* 10`. There is no arithmetic in the grammar, so there is no rule about multiplication either. A **message** is a request to an object: a name, and what goes with it. What happens then is the object's own business.

Smalltalk knows three forms of messages, and this is most of its grammar:

| Form | Example | Read |
|---|---|---|
| unary, only a name | `7 class` | 7, which class are you? |
| binary, a sign | `3 + 4` | 3, add 4 |
| with keywords | `2 between: 1 and: 5` | 2, are you between 1 and 5? |

The message in the last row is called `between:and:`. Its two values stand where they belong in the sentence. Unary messages go first, then binary ones, then those with keywords.

Even a decision is a message. `if` does not exist:

```smalltalk
(3 < 4) ifTrue: [ 'yes' ] ifFalse: [ 'no' ].   "'yes'"
```

`3 < 4` answers the object `true`, and `true` receives `ifTrue:ifFalse:` with two *blocks*, pieces of code in square brackets that have not run yet. The object `true` runs the first one, `false` would run the second. That is polymorphism from chapter @styles, used for the simplest thing in the world. (For speed, Pharo's compiler takes a shortcut here and sends no message. The comment in the method admits it.)

In chapter @styles, Alan Kay said that messages matter more than classes. In the history of the language, Kay gives the reason. An object hides what it knows and how it works, and can be "dealt with only through the exchange of messages". The whole is a bit like thousands of computers connected by a fast network [1]. You can replace one of them without asking the others, as long as it still answers.

### Ask for something that does not exist

```smalltalk
7 applaud
```

A window opens: `Instance of SmallInteger did not understand #applaud`. So the message was sent, and the 7 received it, looked for a method with this name, and found none. Only then was there an error. Close the window.

This is **late binding**: which code a message leads to is decided when the message arrives, and not before. Python does it as well, and says `'int' object has no attribute 'applaud'` while the program runs. Go and Rust look earlier. They refuse to build a program in which a 7 is asked to applaud. You get an error sooner, and you lose what the rest of this chapter lives on: a method can be added after the message has been sent.

### Your first class

Choose "Browse", then "System Browser". From left to right you see packages, classes, groups of methods, and methods. Everything in Pharo is there to be read, about 11,000 classes, including the browser itself. Below, a tab called "New class" holds a pattern. Replace its text with this and press Ctrl and S:

```smalltalk
Object << #Contest
	slots: { #weights };
	package: 'Contest'
```

You have sent a message to the class `Object`, please make a subclass. *Slots* are the fields. Now choose the tab "Inst. side method" and accept these methods one after the other with Ctrl and S. The first line of each is its name:

```smalltalk
initialize

	super initialize.
	weights := OrderedCollection new
```

```smalltalk
add: aText

	weights add: (Number readFrom: aText)
```

```smalltalk
summary

	^ weights size printString , ' pumpkins'
```

`:=` puts a value under a name, `^` returns one, and a full stop separates statements. The comma joins two texts. There is no main program, and nothing was started. The class is simply there now, and you can talk to it:

```smalltalk
Contest new add: '87.5'; add: '112'; summary.   "'2 pumpkins'"
```

The semicolon sends the next message to the same receiver. You can also ask the class about itself:

```smalltalk
Contest selectors.                "its methods"
7 respondsTo: #applaud.           "false"
3 perform: #+ with: 4.            "7"
```

A program that can look at itself and change itself while it runs has **reflection**. The `#` makes a name into a value, so that `perform:with:` can send a message whose name was only decided at run time. Python has `dir()` and `getattr()` for it, Go the package `reflect`. In Smalltalk, the tools are built from it: the browser asks classes for their methods, in the same way as you just did.

## The virtual machine

Chapter @source-to-machine built a tiny machine that puts values on a stack and works with them. When you pressed Ctrl and S, Pharo compiled your method for such a machine. Look at the result:

```smalltalk
(Contest >> #add:) symbolic
```

```text
49 <00> pushRcvr: 0
50 <10> pushLit: Number
51 <40> pushTemp: 0
52 <91> send: readFrom:
53 <92> send: add:
54 <D8> pop
55 <58> returnSelf
```

Read it like the bytecode of Python: put the slot `weights`, the class `Number` and the text on the stack, send `readFrom:`, then `add:`, drop the answer and return. The two instructions with `send:` contain only names. Late binding is visible here: no address, no class, only "whoever is there, this is for you".

Here is the *virtual machine* of chapter @source-to-machine again, the computer that exists only as a program. It has its own instructions, and it looks the same on every real computer. Pharo's virtual machine is the program `vm/pharo`. It carries out the bytecode, translates busy methods with a JIT compiler, and clears up memory [4].

Python hides its machine inside `python3`. In Smalltalk, the border was drawn on purpose. In 1981, Dan Ingalls listed the design principles, and one of them says: "A virtual machine specification establishes a framework for the application of technology" [5]. In plain words: it is written down exactly what the machine must do, and how a computer does that is its own business. Whoever wanted Smalltalk on a new computer had to write the machine once, and everything above it came along. Pharo still works like this. On its server, the image is offered separately for Intel and for ARM processors. The files are the same, bit for bit. Only the virtual machines differ.

Even the machine is mostly written in Smalltalk. A team around Ingalls and Kay did that for Squeak in 1996: they wrote the machine in Smalltalk, tested it there, and let a translator make C from it [6]. Pharo's machine is still made in this way [4].

The word has a second meaning. The Security Book builds its [lab](https://github.com/rbe/security-book/blob/main/chapters/lab/content/lab.md) from virtual machines that imitate a whole computer, with disk and network card, so that an operating system runs inside. The machine of a language imitates a computer that nobody ever built, and it runs one program.

## The image: a living world instead of source files

Where is your class `Contest`? You never chose a file name. Leave Pharo with "Pharo", then "Save and quit", and look:

```console {os=Linux}
$ ls
Pharo.changes                         pharo-local
Pharo.image                           pharo-vm-Linux-x86_64-stable.zip
Pharo14.0-64bit-869e4af.sources       pharo.version
PharoDebug.log                        vm
pharoImage-x86_64.zip
```

It is in `Pharo.image`, together with everything else. A **Smalltalk image** is a file that holds all objects of a running system: classes and methods, your data, and even the open windows. Saving writes the memory down. Starting reads it back and goes on.

You can prove this without a window. `eval` evaluates an expression, `--save` saves the image afterwards. `Smalltalk at: put:` stores an object under a global name. Predict the last three answers:

```console {os=Linux}
$ vm/pharo --headless Pharo.image eval --save "Smalltalk at: #Guests put: 41"
41
$ vm/pharo --headless Pharo.image eval "(Smalltalk at: #Guests) + 1"
42
$ vm/pharo --headless Pharo.image eval "Smalltalk at: #Guests put: 1000"
1000
$ vm/pharo --headless Pharo.image eval "Smalltalk at: #Guests"
41
```

The second command knows a number that the first one set, although that program ended long ago. You wrote no line that stores this number in a file or reads it back. The whole system was saved, and the number was in it. The third command is the counter-check: it did not save, and so its 1000 is gone.

**macOS and Windows:** Do the same in the Playground, with "Save and quit" after the first line and "Quit" after the third.

![Above, the way through files: source files, then compiler or interpreter, then the running program, then the end, where all data is gone. After every change it begins again on the left. Below, the image: classes, browser and debugger, your data and stopped programs lie together on the virtual machine. Saving writes all of it to Pharo.image, starting brings it back, and only your own code goes to Git as text.](../images/image-and-files.svg)
*Figure: With files, a program is a text that comes to life for a moment. In the image, it is alive, and the text is something you can export.*

Three more files belong to it. The `.sources` file holds the source code of Pharo itself, because the image contains only the compiled methods. `.changes` records every change you make, one after the other, so that work can be recovered after a crash. Never edit these files by hand, and keep the image and its changes together [7].

This is also why the browser is part of the program. Ingalls put it sharply: "An operating system is a collection of things that don't fit into a language. There shouldn't be one." [5] Editor, debugger, windows and your own code are objects in the same world. Each can ask the others, and you can change every one of them.

## Debugging: change the program while it runs

Start Pharo again with `vm/pharo Pharo.image`. Open "Browse", "Transcript", a window for output. Then mark these lines in the Playground and press Ctrl and D, for "do it":

```smalltalk
contest := Contest new.
contest add: '87.5'.
ticker := [ [ Transcript show: contest summary; cr. 2 seconds wait ] repeat ] fork.
```

The block runs in the background and writes `1 pumpkins` every two seconds, forever. While it does, go to the browser, choose `summary`, change it, and press Ctrl and S:

```smalltalk {file=src/Contest/Contest.class.st}
	^ weights size printString , ' pumpkins, heaviest ' , weights max printString , ' kg'
```

Watch the Transcript:

```text
1 pumpkins
1 pumpkins
1 pumpkins, heaviest 87.5 kg
1 pumpkins, heaviest 87.5 kg
```

The program was never stopped, and `contest` is still the same object with its weight. Late binding did it. The loop sends `summary` again each time, and from one moment to the next another method answers. `ticker terminate` ends the show.

Working on a running system, with the effect of each change visible at once, is called **live programming**. It has impressed people for a long time. Kay tells of a demonstration in 1979 for Steve Jobs and others from Apple. Jobs did not like that text scrolled in jumps, and asked for a smooth movement: "In less than a minute Dan found the methods involved, made the (relatively major) changes and scrolling was now continuous!" [1]

### Pumpkin forty-two

Now Philippa's afternoon. Mark all of this in the Playground and press Ctrl and P:

```smalltalk
contest := Contest new.
1 to: 41 do: [ :n | contest add: n printString ].
contest add: 'over 150'.
contest summary
```

The debugger opens. Its upper list is the call stack from chapter @memory, newest call on top. Click on the line `Contest>>add:`:

![Pharo's debugger. At the top the stack with Contest>>add: selected, in the middle the source code with readFrom: aText marked, below the variables: aText is 'over 150', weights is a collection with 41 items.](../images/debugger.png)
*Figure: The program has stopped, but it has not ended. The value `over 150` is there, and so are the 41 weights.*

This is no report about a dead program. The objects below are the real ones, and the code in the middle can be edited. Keep only the digits and the point:

```smalltalk {file=src/Contest/Contest.class.st}
	weights add: (aText select: [ :each |
		each isDigit or: [ each = $. ] ]) asNumber
```

`select:` keeps the characters for which the block answers true, and `$.` is the character for a point. Press Ctrl and S. The method starts over with the same text, and the button "Proceed" becomes active. Click it. The Playground gets its answer as if nothing had happened: `'42 pumpkins, heaviest 150 kg'`.

Whether 150 is the right number for "over 150" is a question for the referee. And a text without any digit still makes trouble. The debugger gives you a second chance, but it does not think for you.

> **Careful:** Changing a program that runs is wonderful on your desk. On a server that others use, it means that nobody checked the change before it was live. Repair there in the same way as anywhere else: test, commit, deliver.

## Test-driven development in small steps

Smalltalk had fast feedback, but it "lacked a testing culture", as Kent Beck complained [8]. So Beck wrote a small framework in which tests are ordinary objects and methods. It is called SUnit. In 1997, Beck and Erich Gamma wrote its sister JUnit for Java, on a flight to a conference [9]. The module `unittest` of Python names JUnit as its model [10]. Most test tools of today have learned from this family.

SUnit led Beck to a second idea. As a child, Beck had read in a book on programming that one should prepare the expected output first, and only then write the program. Years later this came back. Beck tried it with SUnit, writing the test before the code, and stayed with it [11]. The idea was older, and Beck, who calls it a rediscovery, gave it a name and a rhythm.

**Test-driven development** (TDD) means that every piece of behavior begins as a failing test. Beck's own description has five steps [12]:

1. Write a list of the cases you want to cover.
2. Turn exactly one of them into a test, and see it fail.
3. Change the code until this test and all earlier ones pass.
4. Tidy up, if it is needed.
5. Go back to 2 until the list is empty.

### The task: related notes

Aimee finds notes that contain a word. It cannot say yet which notes belong *together*. Let us try that out in Pharo, before anybody builds it into the service. The list:

- Two notes are related if they share a word.
- The note with the most shared words comes first.
- Words that stand in many notes do not count.

Some groundwork is ready: a class `Note` that knows its name and its words, a class `Shelf` that holds notes, and a test class with four small notes. Take `start.st` from the folder `smalltalk` of the repository [software-development-examples](https://github.com/rbe/software-development-examples), and load it in the Playground with Ctrl and D. Put your own path in:

```smalltalk
CodeImporter evaluateFileNamed: '/home/you/software-development-examples/smalltalk/start.st'
```

The package `Aimee` appears in the browser. The method `setUp` in `ShelfTest` runs before each test and makes everything fresh:

```smalltalk {file=src/Aimee/ShelfTest.class.st}
	heating := Note name: 'heating' text: 'Valve behind the shelf, paint peels'.
	paint := Note name: 'paint' text: 'Paint for hall and cellar'.
	valve := Note name: 'valve' text: 'Main valve behind a mirror'.
	tax := Note name: 'tax' text: 'Letter by Friday'.
	{ heating. paint. valve. tax } do: [ :each | shelf add: each ]
```

### Step 1: a missing method is no accident

From here on, a method that belongs to a file is shown as it stands there: first the class, then `>>`, then the name, and the body in brackets. In the browser and in the debugger you type only the name and the body. Choose `ShelfTest`, then "Inst. side method":

```smalltalk {file=src/Aimee/ShelfTest.class.st}
ShelfTest >> testFindsSharedWord [

	| related |
	related := shelf relatedTo: heating.
	self assert: (related includes: valve).
	self deny: (related includes: tax).
	self deny: (related includes: heating)
]
```

`| related |` declares a local variable, and `deny:` is the opposite of `assert:`. Press Ctrl and S. Pharo remarks that nobody implements `relatedTo:`, and accepts the test all the same. In front of its name is now a gray dot. Click it to run the test.

![Pharo's debugger with the title "Instance of Shelf did not understand #relatedTo:". On the left the test, with the message marked. On the right a form with the class Shelf and a button "Create method".](../images/missing-method.png)
*Figure: The test asks for something that does not exist yet. The debugger offers to create it.*

The program is standing in the middle of the test, waiting for a method. Click "Create method". Pharo makes an empty one and moves into it. You write its body right there, with the real shelf and the real note visible below:

```smalltalk
relatedTo: aNote

	^ notes select: [ :each |
		each ~= aNote and: [ (self wordsIn: each and: aNote) isNotEmpty ] ]
```

Read `~=` as "is not". `wordsIn:and:` does not exist either. We pretend that it does, because the sentence is clear with it. Ctrl and S, "Proceed", and the debugger stops at the next gap. Again "Create method":

```smalltalk
wordsIn: aNote and: anotherNote

	^ aNote words intersection: anotherNote words
```

`words` answers a set, in lower case, and `intersection:` keeps what is in both. Ctrl and S, "Proceed", and the test runs to its end. The dot turns red anyway, because Pharo counts the error from the beginning. Click it again: green.

You have written the program from its use inward. Each method got its name from the place that needed it, and none was written on suspicion.

### Step 2: the order

```smalltalk {file=src/Aimee/ShelfTest.class.st}
ShelfTest >> testMostSharedWordsFirst [

	self assert: (shelf relatedTo: heating) asArray equals: { valve. paint }
]
```

`valve` shares two words with `heating`, `paint` only one. But `paint` was put on the shelf first. Predict, then click:

```text
TestFailure: Got an Array(paint valve) instead of an Array(valve paint).
```

Red for the right reason. Close the debugger and sort the result:

```smalltalk {file=src/Aimee/Shelf.class.st}
Shelf >> relatedTo: aNote [

	| related |
	related := notes select: [ :each |
		each ~= aNote and: [ (self wordsIn: each and: aNote) isNotEmpty ] ].
	^ related sorted: [ :a :b |
		(self wordsIn: a and: aNote) size >= (self wordsIn: b and: aNote) size ]
]
```

`sorted:` takes a block that says when `a` may stand before `b`. Both tests are green.

### Step 3: "the" is no relationship

Try it on the forty notes of the collection, again with your own path:

```smalltalk
shelf := Shelf new.
shelf readFolder: '/home/you/aimee/collection' asFileReference.
(shelf relatedTo: (shelf noteNamed: '2026-01-06-heating.txt')) size
```

The answer is 34. Nearly every note is related to the heating, because nearly every note contains "the". You know this from chapter @algorithms, where frequent words counted little. Here the simplest rule will do: a word that stands in more than three notes does not count. First the test:

```smalltalk {file=src/Aimee/ShelfTest.class.st}
ShelfTest >> testCommonWordsDoNotCount [

	#( 'The bike' 'The train' 'The bins' ) do: [ :each |
		shelf add: (Note name: each text: each) ].
	self assert: (shelf relatedTo: (shelf noteNamed: 'The bike')) isEmpty
]
```

Together with the heating, "the" now stands in four notes. The test is red. The code gets one new method, and `wordsIn:and:` uses it:

```smalltalk {file=src/Aimee/Shelf.class.st}
Shelf >> isCommon: aWord [

	^ (notes count: [ :each | each words includes: aWord ]) > 3
]
```

```smalltalk {file=src/Aimee/Shelf.class.st}
Shelf >> wordsIn: aNote and: anotherNote [

	^ (aNote words intersection: anotherNote words)
		reject: [ :each | self isCommon: each ]
]
```

Three green dots. Ask the collection again. Of the 34, 7 notes are left, and the first two are these:

```text
2026-02-02-main-valve.txt
2026-07-03-hall-paint.txt
```

The note about the heating says that the valve is behind a shelf and that there is paint in the cellar. A person would have named the same two.

It does not always go so well. For the beer garden by the river, the first answer is the note about the passport. What they share is the word "takes": the food takes long, the passport takes six weeks. All tests are green, and the answer is nonsense. Tests hold what you thought of. Nobody had thought of this, and no rule about letters will know that a beer garden is closer to a roof café than to an office. The idea is worth keeping, and what it needs is meaning. Part III returns to it, in chapter @semantic-search.

### What TDD costs, and where it ends

TDD is disputed. In 2014, David Heinemeier Hansson, who made the web framework Ruby on Rails, argued about it with Beck in public. The strongest objection: whoever insists on testing every piece alone splits a program into layers that serve only the tests and make each change harder. Beck answered that it depends, and that not every task suits TDD [13]. When you do not know yet what you want, a Playground is the better tool. When you do know, the test is a good place to say it.

This is where an AI comes in. "Find related notes" is a wish, and there are a hundred ways to fulfill it. `{ valve. paint }`, in this order, is a request that can be checked. Write one test, let the AI make it green, read what it did, and go on to the next. In small steps, you find the wrong turn after ten lines and not after four hundred.

> **Remember:** Red first, for the reason you expected. Then only as much code as green needs. Then tidy up.

## Image and Git

An image is one binary file of about 60 megabytes. Git can store it, but `git diff` shows nothing useful, and two people cannot merge theirs. So the source code has to come out of the image, as text. Pharo brings two things for that:

- **Tonel** is a format with one text file per class [14].
- **Iceberg** is the window that connects the image with Git [7].

Choose "Browse", "Git Repositories Browser", then "Add" and "New repository". Enter `aimee-pharo` as the project name. Double-click the new line, click "Add package" and tick `Aimee`. Then "Commit": a window shows every method as a change of its own. Write a message and click "Commit". If a second window lists remarks about style, click "Commit" there too.

Behind this is an ordinary repository. It lies in `pharo-local/iceberg` beside your image:

```console {os=Linux}
$ cd pharo-local/iceberg/aimee-pharo
$ git log --oneline --stat
0e549a9 Find related notes
 .project                     |  3 +++
 src/.properties              |  3 +++
 src/Aimee/Note.class.st      | 44 ++++++++++++++++++++++++++++++++++++
[...]
```

Your identifier and your numbers of lines will differ. In the folder `src/Aimee`, the file `Shelf.class.st` holds the methods in the form in which this chapter has printed them. All you know from chapter @versions works here: branches, diffs, a copy on another computer. In a fresh image, Iceberg can load the package from the repository again [7].

What does not come along is the rest of the world: the number `Guests`, the open windows, the shelf with forty notes. Git holds what you *wrote*, the image what has *happened* since. That leads to a rule which Pharo's own book gives too: treat images as something to throw away, and keep your code in Git [7]. An image that was never replaced is like a workshop that was never cleared out. Everything works, and nobody can say why.

## Pharo, Squeak, Cuis

"Smalltalk" usually means Smalltalk-80, the version that Xerox released. Several free systems descend from it:

| System | Since | Its character |
|---|---|---|
| Squeak | 1996, by the team around Ingalls and Kay [6] | the common ancestor of the other two; version 6.1 came out in August 2026 [15] |
| Cuis | 2004, by Juan Vuletich, from Squeak 3.7 [16] | stays close to Smalltalk-80 and keeps complexity to a minimum [17] |
| Pharo | 2008, as a branch of Squeak [7] | changes boldly, comes with Git and modern tools, one large version after another |

The language is nearly the same in all three, and your `Shelf` would need few changes. Take Pharo for building programs, Cuis if you want to understand a whole system down to the ground, and Squeak if you are curious about the original spirit.

## What stayed behind when files won

Smalltalk did not lose everywhere. Windows that overlap were at home at Xerox before Apple saw them [1]. Test frameworks, as you have seen, went out from here. But in daily work, files won. The reasons are good ones:

| | Files | Image |
|---|---|---|
| Other tools | every editor, `grep`, Git, an AI assistant | only what is built into the image, or an export |
| Starting state | the same each time, from the text | whatever has piled up |
| Several people | merge texts | merge only through the export |
| After a change | build, start, bring back the situation | go on |
| Who knows the program? | the compiler, for a moment | the running system, always |

The last two rows are what stayed behind, and people keep rebuilding them. A notebook such as Jupyter keeps values alive between pieces of Python, with the image's old weakness: nobody knows in which order things ran. Web tools exchange code in the open page. Python's debugger lets you look at a stopped program, and then you start again from the top.

You can take some of it home without changing your language:

- Make the way from a change to its effect short. If your tests take a second, you run them after every step.
- Save the situation. Philippa's program should have written each weight to a file at once, as Aimee does.
- Think of an object as somebody you send a message to, and ask first what it should answer.

## Exercise: loners

Some notes have no relatives at all. `loners` should find them. You develop it test-first, and in the middle you pull the plug.

### Part A: the red test (10 minutes)

Write a method `testFindsLoners` in `ShelfTest`. Which of the four notes from `setUp` has no relative? Write down the message you expect in the debugger, then run the test.

### Part B: leave in the middle (10 minutes)

The debugger is open, and `loners` is missing. Do not create it yet. Write down what will still be there after a restart: the test, the class, the window of the debugger, the half-finished run. Then choose "Pharo", "Save and quit". Start Pharo again and compare.

### Part C: go on (10 minutes)

Create the method in the debugger that has come back, and click "Proceed". One line is enough. Then ask your shelf with the forty notes for its loners.

### Part D: on your own (20 minutes)

The notes about the dentist and the bicycle are related, because both contain a `4`. Decide whether a number alone should make two notes relatives, and write the test that says so before you change any code. There is no solution here, but [the checks](#how-to-check-your-solution) say when you are done.

<details>
<summary>Hints for the solution</summary>

**Part A.** Only the letter about taxes shares no word with another note:

```smalltalk {file=src/Aimee/ShelfTest.class.st}
ShelfTest >> testFindsLoners [

	self assert: shelf loners asArray equals: { tax }
]
```

The debugger says `Instance of Shelf did not understand #loners`.

**Part B.** Everything is still there, also the debugger, and in it the test at the same line. A stopped program consists of objects like everything else, and the image holds all objects.

**Part C.** The method uses what is already tested:

```smalltalk {file=src/Aimee/Shelf.class.st}
Shelf >> loners [

	^ notes select: [ :each | (self relatedTo: each) isEmpty ]
]
```

**Part D.** `each isAllDigits` tells you whether a word consists of digits only. Think of the note that says "Mill Street 4" before you decide.

</details>

### How to check your solution

- All four tests are green, each after having been red once.
- In the collection, exactly two notes are loners, `2026-03-28-gruen.txt` and `2026-05-09-strasse.txt`. Both are in German, among notes in English.
- After the restart in part B, you could go on without repeating a step.
- Counter-check: change the `3` in `isCommon:` to `300`. `testCommonWordsDoNotCount` must turn red, and only this one. Then change it back.
- Part D: your new test was red with the old code and is green now, and the four others are still green. Ask for the relatives of the dentist again: the bicycle is there or not, as your test says.

## Summary

- In Smalltalk, everything is an object, and work gets done by messages. Late binding decides only on arrival which method answers.
- The virtual machine carries out bytecode and hides the real computer. The image holds all objects of the system and comes back exactly as it was saved.
- Source files describe a program that has to be started. In the image, the program exists, and you change it from inside.
- Test-driven development goes from a red test to a green one in small steps. It holds what you thought of, and nothing more.
- Code belongs in Git, also when it lives in an image. Images are for throwing away.

At the next village fair, Philippa weighs in Pharo and saves the image after each pumpkin. The big one from last time won, by the way. The referee decided that "over 150" is a weight, for that year.

### Review questions

1. Why is `3 + 4 * 10` in Smalltalk 70?
2. A running loop uses a method that you have just changed. Why does it use the new version without a restart?
3. What is in the image that is not in the Git repository, and which of the two would you rather lose?
4. The image from Pharo's server is the same file for Intel and ARM processors. How can that be?
5. You ask an AI for a function. What do you gain if you write one failing test first?

<details>
<summary>Answers</summary>

1. There are only messages, and those with a sign are sent from left to right. 3 receives `+ 4`, and the answer 7 receives `* 10`.
2. The loop sends a message each time and looks for the method when it arrives. That is late binding.
3. Objects: data, windows, stopped programs, and the whole system. The image can be made again from a fresh one and the repository. Work that is only in the image is gone with it.
4. It contains objects and bytecode for the virtual machine. Only the machine is different for each processor.
5. The request is exact, you can check the result without reading everything, and a wrong turn shows after a few lines. You also know that the test can fail.

</details>

### New terms

message, late binding, reflection, Smalltalk image, live programming, test-driven development. Short explanations are in the glossary (chapter @glossary).

### What comes next

Ingalls wanted no operating system at all. You have one, and it has been looking after your programs since [the first chapter](#chapter-first-program): it starts them, gives them memory and decides which files they may open. Chapter @operating-system meets it in person, and Aimee gets a part that keeps running there.

## Sources {-}

1. Alan C. Kay: "The Early History of Smalltalk", 1993, <https://worrydream.com/EarlyHistoryOfSmalltalk/>
2. Pharo, "Pharo 14 released", 26 October 2026, <https://pharo.org/news/2026-10-26-Pharo14Release.html>
3. Pharo Launcher documentation, "Installation", <https://pharo-project.github.io/pharo-launcher/installation>
4. Pharo VM, README and wiki pages "Slang" and "Glossary", <https://github.com/pharo-project/pharo-vm>
5. Daniel H. H. Ingalls: "Design Principles Behind Smalltalk", BYTE, August 1981, <https://www.cs.virginia.edu/~evans/cs655/readings/smalltalk.html>
6. Dan Ingalls, Ted Kaehler, John Maloney, Scott Wallace, Alan Kay: "Back to the Future: The Story of Squeak, A Practical Smalltalk Written in Itself", <https://ftp.squeak.org/docs/OOPSLA.Squeak.html>
7. "Pharo by Example 9", preface, chapters "Getting Started with Pharo" and "Publishing and packaging your first Pharo project", <https://github.com/SquareBracketAssociates/PharoByExample9>
8. Kent Beck: "Simple Smalltalk Testing: With Patterns", <https://swing.fit.cvut.cz/projects/stx/doc/online/english/tools/misc/testfram.htm>
9. Martin Fowler: "Xunit", <https://martinfowler.com/bliki/Xunit.html>
10. Python documentation, "unittest: Unit testing framework", <https://docs.python.org/3/library/unittest.html>
11. The Pragmatic Engineer, "How Kent Beck shapes the software engineering industry", interview, <https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software>
12. Kent Beck: "Canon TDD", 11 December 2023, <https://newsletter.kentbeck.com/p/canon-tdd>
13. Martin Fowler: "Is TDD Dead?", conversations with Kent Beck and David Heinemeier Hansson, May and June 2014, <https://www.martinfowler.com/articles/is-tdd-dead>
14. Tonel, README, <https://github.com/pharo-vcs/tonel>
15. The Weekly Squeak, "Squeak 6.1 released", 16 August 2026, <https://news.squeak.org/2026/08/16/squeak-6-1-released/>
16. "A short history of Cuis", <https://mmontone.github.io/Cuis-Website/CuisHistory>
17. Cuis Smalltalk, README of version 7.11, <https://github.com/Cuis-Smalltalk/Cuis-Smalltalk-Dev>

The village fair, Philippa, the referee, the pumpkins and all notes are invented.
