# Usability: programs people understand

**Learning goal:** After this chapter you can find the places where people fail with your program, explain why, and repair them, and you have watched somebody use it.

**Prerequisites:** chapters @web-application, @login and @information. Part A and part B of the exercise use Aimee as it stands after chapter @login. You need Python and a browser, and three people who have half an hour for you.

> **Tested with:** The programs in Python were run on Ubuntu 26.04 LTS with Python 3.14.4, and the two pages in Chromium, where a program did the clicking. So the book has no times of its own for hitting a target: that program always needs the same time. Nobody was watched for this chapter. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. Other browsers were not tried out. State: December 2026.

## The wrong button: whose fault is it?

Ines wrote a small program for the kitchen of a nursery. It shows which child must not eat what. On Tuesday, the cook looks for "Mila", finds her, and wants to empty the search field for the next name. Next to the field is a button, "Clear". One click, and the list of 41 children is empty.

"You have to read what it says," says Ines. The cook did read it. It said "Clear".

The program has no fault that a test would find. The button does exactly what Ines meant. And the cook made a mistake that many people would have made. The psychologist Donald Norman has a rule for such cases, and a chapter of Norman's best-known book carries it as its title: "Human error? No, bad design" [1]. If one person presses the wrong button, that may be chance. If the next one does it too, the button is wrong.

**Usability** is the word for what is missing here. The standard ISO 9241-11 asks three questions: do certain people, in a certain situation, reach their goal with it? How much effort does it take? And are they content? [2] The words "certain people" and "certain situation" matter. A program is not usable in itself. It is usable for a cook with wet hands and no time.

Ines was the worst person to judge the program, because nobody else had used it so often, and nobody else knew where everything was. Asking an AI for a better page would have brought one that looks like a thousand others, from an author that has never stood in a kitchen.

## What people see, and what they think it does

Between a person and a program there are two gaps. Norman calls them gulfs [1]:

- **Before the action:** I know what I want. How do I do it here?
- **After the action:** something has happened, or nothing. What was it, and is it what I wanted?

You have fallen into both. With a door that has a handle and still has to be pushed, it is the first. With a lift button that does not light up, it is the second, and so you press it four times.

![A person with a goal stands on the left, a program with a state on the right. The arrow to the program asks: how do I do it? The arrow back asks: what has happened? Signifiers bridge the first way, feedback the second.](../images/gulfs.svg)
*Figure: Most trouble with programs is on one of these two arrows. Ask which one before you repair anything.*

Three tools bridge the gaps, and all three have names:

| Name | What it is | In Ines's program |
|---|---|---|
| **signifier** | a sign that says what can be done here | a blue underlined word is a link, a box with a label is a field |
| **feedback** | an answer to every action, at once | "3 children found" |
| **mental model** | what the user believes about how it works inside | "Clear belongs to the search field, because it stands beside it" |

The last one is the hardest, because you cannot see it. People build their model from what they see and from all the programs they have used before. The cook's model was sensible: things that stand together belong together. The program had another one. When the two differ, it is easier to change the program than all its users.

So the repair of the button starts with its words and its place. It could say "Delete all 41 children", stand far away from the search field, and look different. Even better: does the kitchen need this button at all?

> **Remember:** Name a button by what will happen, with a verb and an object: "Delete note", "Send order". "OK", "Clear" and "Submit" leave the question open.

## From typing to pointing: Sketchpad and the mouse

For a long time, the first gulf was wide. Whoever wanted something from a computer had to know its language by heart. In January 1963, Ivan Sutherland submitted a dissertation at MIT about a program called Sketchpad. A user drew on the screen with a pen of light, and moved and changed what was there. Until then, Sutherland wrote, "we have been writing letters to rather than conferring with our computers" [3].

At the Stanford Research Institute, Douglas Engelbart worked on the question of how computers could help people think together. That needed a quick way to point at something on a screen. Engelbart had the idea of a small box on wheels, and Bill English built it, in 1963 and 1964. The group did not simply believe in its invention: it measured the *mouse* against light pens, joysticks and a lever for the knee, and the mouse won [4]. On 9 December 1968, Engelbart showed the whole system in San Francisco to more than a thousand people: text edited on a screen, windows, links from one document to another, and a colleague far away, in a picture on the same screen [4][5].

The Smalltalk group around Alan Kay (chapter @smalltalk) and later the personal computers took this up. It is called **direct manipulation**: you see the thing, you touch the thing, and it changes at once, in small steps that can be taken back. Nobody needs to remember a command, because everything possible is in sight.

It has a price. What is in sight takes up room, and pointing is slow. Chapter @operating-system showed what a line of text at the command line can do that no mouse can: be repeated, combined and written down. So the question is once more who uses it, how often, and for what. A good program often has both: a button for the first day, and a key for the hundredth.

## Modes: the same key, another effect

Larry Tesler worked at the laboratory Xerox PARC on programs for writing. In the editors of the time, the letter `i` could write an i or start inserting, and `d` could write a d or delete something. It depended on the state the program was in. Before writing more code, Tesler sat down with Sylvia Adams, who had never used such an editor, in front of an empty screen, and asked what one would do to change a text. "I would point there, and then I would type what I wanted" [6]. That was the solution. Tesler's editor Gypsy worked that way, and "copy and paste" seems to have got its name there [7].

A **mode** is a state in which the same action does something else. Everybody who has written a password with Caps Lock on knows the problem. The user makes no mistake in thinking. They are in another state than they believe.

You cannot avoid all modes. These habits take away their danger:

- Show the state where the eye already is, and not in a corner. A form in which you are changing something looks different from one in which you are only reading.
- Let a state last only as long as somebody holds it, like the Shift key.
- Do not reuse a key or a place. If a button says "Edit" and after a click "Delete" stands in the same spot, the second click of an impatient person deletes.

## Undo is better than "Are you sure?"

Ines has an idea: before the list is emptied, the program shall ask "Are you sure?" Will that help?

For a week. After that, the click on "Yes" belongs to the action. Whoever deletes something ten times a day no longer reads the question. The finger is faster than the eye. Jef Raskin, who started the Macintosh project at Apple, therefore argued in "The Humane Interface" in 2000 against the box with "OK" and "Cancel": people click it out of habit, just when it matters. The whole computer should have one undo that always works the same way [8]. Raskin's son Aza put it in one sentence: "Never use a warning when you mean undo" [9].

So do it at once, say what you did, and offer the way back. The folder `usability` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) has the page `undo.html`. Open it in your browser. This is its heart:

```javascript {file=undo.js}
function remove(index) {
  const before = entries;
  const removed = entries[index];
  entries = entries.filter((_, place) => place !== index);
  show(`"${removed}" is deleted. `, () => {
    entries = before;
    show(`"${removed}" is back.`);
  });
}
```

`filter` makes a new list without the entry, and the old one stays as it was in `before`. That is the immutable data of chapter @styles, and here it pays off: to undo means to take the old list again. `show` draws the list and the message, and if it gets a function, it puts a button "Undo" beside the message. The message stands in an element with `role="status"`, so that a screen reader reads it out.

A real program must also say how long the way back stays open. And some things cannot be taken back: an email that has been sent, a payment. There the question has its place, if it is rare and says what will happen. "Pay 340 euros to the plumber?" is a question that people read. It even helps when somebody else has set the trap. In the chapter ["The Mail That Is in a Hurry"](https://github.com/rbe/security-book/blob/main/chapters/urgent-mail/content/urgent-mail.md) of the Security Book, a false parcel service asks for 1.99 euros, but the banking app asks about 1,990.00. Mira reads it and presses "Decline". Chapter @design-patterns gives Aimee an undo for its notes.

## How fast is fast enough?

A program that answers late is hard to understand, because the second gulf gets wider with every second. Jakob Nielsen names three limits. They are older than the web, because they belong to people and not to computers [10]:

| Answer within | What the user feels | What the program should do |
|---|---|---|
| 0.1 seconds | I did that myself | nothing more |
| 1 second | the computer is working, my thought goes on | perhaps a small sign |
| 10 seconds | I am waiting | show how far it is, and offer to stop |
| more | I go and get a coffee | go on in the background, and give a message at the end |

Look at the first row again. If a button does not change at all within a tenth of a second, people press it a second time. Then the order is placed twice. So show at once that the click has arrived, even if the result takes longer.

Measure your own program against these limits as in chapter @faster, and with a slow connection too. Developers have fast computers and sit beside the server.

## Count before you build: keystrokes and targets

Which way of working is quicker? You can ask that before a single line is written. Stuart Card, Thomas Moran and Allen Newell published a simple method in 1980, the *keystroke-level model*. It takes a task apart into the smallest steps and adds up a fixed time for each [11]. `strokes.py` uses the times from a later guide by David Kieras [12]:

```python {file=strokes.py}
SECONDS = {
    "K": 0.28,  # press a key
    "P": 1.1,   # point at something with the mouse
    "C": 0.2,   # click: press the button and let it go
    "H": 0.4,   # move the hand between keyboard and mouse
    "M": 1.2,   # think: decide, remember, look for something
}
```

Now describe a search for "terrace" in Aimee, seven letters, in three ways. The first: think, hand to the mouse, point, click into the field, hand back, think, seven keys, think, hand to the mouse, point at the button, click. As letters: `M H P C H M K7 M H P C`.

```python {file=strokes.py}
def seconds(steps):
    total = 0
    for step in steps.split():
        count = int(step[1:] or 1)
        total += count * SECONDS[step[0]]
    return total
```

Which step costs most? Guess first.

```console {os=all}
$ python3 strokes.py
 9.36 s  click into the field, type, click the button
 7.94 s  click into the field, type, press Enter
 4.64 s  the cursor is in the field already, press Enter
```

Typing the word takes 1.96 seconds in all three. The rest is thinking and moving. A cursor that waits in the right field saves more than three seconds with each search, and no faster server can give you that.

Do not trust the second decimal. The model describes practiced people who make no mistakes, and even then it is off by about a fifth [11]. It is good for comparing two ways, and it says nothing about whether somebody finds the way at all.

### Large and near: Fitts's law

Why 1.1 seconds for pointing? That is only an average. In 1954, the psychologist Paul Fitts measured how long people need to hit a target, and borrowed the calculation from a neighbor: Claude Shannon's theory of information, which you know from chapter @information. In today's form, the difficulty of a target is `log2(distance / width + 1)`, in bits, and the time grows evenly with it [13]. This is **Fitts's law**.

`pointing.html` measures it on you. Predict first: how much longer do you need for a square of 16 pixels than for one of 128, at the same distance?

```javascript {file=pointing.js}
    const sorted = times.get(size).sort((a, b) => a - b);
    const middle = sorted[Math.floor(sorted.length / 2)];
    const bits = Math.log2(400 / size + 1);
```

The page shows the middle one of your times for each size, so that a single slip does not count, and beside it the bits: 4.7 for the smallest square and 2.0 for the largest. If you like, try it once more with a finger on a phone.

What follows from it? What is needed often should be large and near. The whole row of a list can be a link, and not only its title. And what does harm should stand far away from what is needed often. Had Ines known Fitts, "Clear" would have been in another corner.

## Words on the screen

Most of what a program says, it says in words, and mostly they are written last, by whoever was in a hurry. Give them the same care as the names in your program. Read the left column as a cook, and then the right one:

| Instead of | Better |
|---|---|
| Error 1062: duplicate entry | There is already a child called Mila. Add the first letter of the last name. |
| Invalid input | The date needs a year, for example 2026-05-14. |
| Operation completed successfully | Saved. |
| No results | Nobody has "seasame". Did you mean "sesame"? |

A good **error message** says what happened, in the words of the user, and what they can do now. It does not blame anybody. The details for you, with the number and the stack trace, belong in the log, the file in which a program notes for its makers what it did. And whatever the user has typed is still there afterwards. Whoever loses a long text because of a missing date does not write it a second time.

Better than a good message is none. If the field accepts `14.5.2026` and `2026-05-14`, half of the errors disappear.

### Speak the content, not the screen

Not everybody looks at a screen. T. V. Raman is a computer scientist who cannot see, and wrote Emacspeak in the 1990s, a speech interface for the editor Emacs. Usual screen readers read out what is on the screen, and the listener has to rebuild the picture in their head. Emacspeak, in Raman's words, "does not speak the screen" [14]. It speaks what the program knows: that this is a heading, that this word is spelled wrongly.

There is a lesson in it for every program. Keep the content apart from its appearance, and you can show it, read it aloud, print it, and hand it to another program. That is why Aimee has an interface with JSON beside its pages, and why its pages use `<label>` and `<h1>` instead of large bold letters. Chapter @web-application had the rules for it.

## Watch somebody: the usability test

All of this only helps you to guess better. The proof is to watch. A **usability test** needs no laboratory. It needs a person, a task, and your silence:

1. **Choose people** who resemble the users, and not other programmers.
2. **Give them a task, without the way.** "You want to know what you noted about the terrace in May", and not "Use the search field with `since:`".
3. **Ask them to think aloud:** what they are looking for, what they expect, what surprises them.
4. **Say nothing.** This is the hard part. When they are stuck, count to thirty. If they ask, ask back: "What would you expect?"
5. **Write down what they do,** and what they say as the second thing. People are polite. "Very nice," they say, after four minutes of looking for the button.
6. **Say at the beginning** that you are testing the program and not them. Ask before you record anything, and write down no names.

How many people do you need? Nielsen's answer has become famous: five find 85 percent of the problems [15]. The calculation behind it assumes that each person runs into about a third of all problems, and into each problem with the same chance. Is that so? `five.py` calculates with that assumption, and with another one: eight problems that hit nearly everybody, and twelve that are rare. The average is the same.

```python {file=five.py}
EQUAL = [0.31] * 20
MIXED = [0.61] * 8 + [0.11] * 12


def expected(chances, people):
    """The share of the problems that at least one of the people runs into, on average."""
    return sum(1 - (1 - chance) ** people for chance in chances) / len(chances)
```

`(1 - chance) ** people` is the chance that nobody notices a problem. What is left up to 1 is the chance that at least one does.

```console {os=all}
$ python3 five.py
 1 people: equal 31%, mixed 31%
 3 people: equal 67%, mixed 55%
 5 people: equal 84%, mixed 66%
10 people: equal 98%, mixed 81%
15 people: equal 100%, mixed 90%
1000 groups of five, mixed: from 45% to 95%
```

With mixed problems, five people find two thirds on average, and a single group anything from 45 to 95 percent. Laura Faulkner saw the same with real people in 2003: of many groups of five, some found 99 percent of the problems, and others only 55 [16].

So is five wrong? As a promise, yes. As a habit, it is good. Nielsen's own advice was to test three times with five people and to repair in between, rather than once with fifteen [15]. And three people are far more than nobody. The problems that hit everybody show up with the first one.

### Can an AI do that?

You can give an AI a picture of your page and ask what a new user might not understand. You get a useful list: unclear words, weak contrast, a button without an object. Treat it like the advice of a colleague who has read a lot. It does not replace the test, because the AI has read the same books as you, and it does not know what the cook wanted. What it is very good at: write ten versions of an error message, from which you choose.

## Exercise: watch three people

### Part A: your own guesses (15 minutes)

Look at the search page of Aimee, or at a program of your own. Write down five places where somebody could fail, and for each the gulf: before or after the action. Put the list away.

### Part B: watch (60 to 90 minutes)

Ask three people, one after the other. Give each the same three tasks, for example: find what was noted about the terrace since May; add a note about the bike; find that note again. Follow the six points above. Write down every moment in which somebody stops, goes back, or says "hm".

### Part C: compare and repair (30 minutes)

How many of your five guesses came up? What came up that was not on the list? Choose the one problem that cost most, and repair it with the smallest change you can think of. Describe the task with the letters of `strokes.py` before and after.

### Part D: the cursor (15 minutes)

In HTML, the word `autofocus` in an `<input>` puts the cursor there when the page opens. Try it on Aimee's search page. When does it help, and whom could it disturb?

<details>
<summary>Hints for the solution</summary>

**Part A and C.** Typical candidates in Aimee: the words `and` and `not`, which look like normal words; `since:2026-05`, which nobody guesses; and a search without hits that does not say why. If none of your guesses came up, that is a good result too: you have learned that you cannot guess it.

**Part B.** If somebody fails completely, end the task kindly and go on with the next. "That is exactly what I wanted to know" is a true sentence.

**Part D.** On the page for searching, nearly everybody wants to type, so the cursor saves a click each time. But a screen reader then begins at the field and skips what stands above it, and on a phone, the keyboard covers half of the page. So do it only where typing is the one purpose of a page, and with nothing important before the field.

</details>

### How to check your solution

- You have notes about three people, with at least one moment that surprised you.
- You wrote down your guesses *before* the test, and can say how many were right.
- After the repair, a fourth person does the same task. This is the counter-check: do they stop at the same place?
- Every button in your program is named after what it does.

## Summary

- If people keep making the same mistake, look for it in the program.
- There are two gulfs: how do I do it, and what has happened? Signifiers and feedback bridge them, and the words and places must fit the model in the user's head.
- In a mode, the same action does something else. Avoid modes, or show them where the eye is.
- Undo beats a question that nobody reads. Keep the question for what cannot be taken back.
- React within a tenth of a second, show progress after one, and let people do something else after ten.
- Count steps before you build. What is used often is large and near, and what does harm is far away.
- Watch real people, early and more than once. Three are far better than none, and five are no guarantee.

Ines sat in the kitchen for a morning and said nothing. The button is gone. Nobody had ever wanted to empty the list. Next to the search field there is now a small cross, and the cook has not noticed that anything changed. That was the best review of the year.

### Review questions

1. A door has a handle and has to be pushed. Which gulf is this, and which tool would help?
2. A program asks "Are you sure?" before each deletion. Why does that help so little?
3. A page needs four seconds for a search. What should happen in the first tenth of a second, and what after one second?
4. Your model says 5 seconds for one way and 4.8 for the other. What do you conclude?
5. Five people had no trouble with your program. Is it usable?
6. Why should you describe a task in a usability test without naming the button?

<details>
<summary>Answers</summary>

1. The gulf before the action. The handle is a wrong signifier: it says "pull". A plate in place of the handle says "push" without a word.
2. The answer becomes a habit, and the finger is faster than the eye. Undo helps after the mistake, when the user has noticed it.
3. At once, the page shows that the click has arrived. After about a second, it shows that it is working, and it does not let the user send the same search twice without noticing.
4. Nothing. The model is off by about a fifth, so the two are equally fast for it. Decide by something else, for example by what is easier to find.
5. For these five and their tasks, it was. Rare problems may have stayed hidden, and other people in another situation may fail.
6. Otherwise you test whether they can follow instructions. In real life, nobody tells them the name of the button.

</details>

### New terms

usability, signifier, feedback, mental model, direct manipulation, mode, Fitts's law, error message, usability test. Short explanations are in the glossary (chapter @glossary).

### What comes next

The users now understand what Aimee does. Do its developers? Before the program grows further, chapter @clean-code goes back to one function of the search and asks what makes a program readable for somebody who sees it for the first time. In half a year, that will be you.

## Sources {-}

1. Don Norman: The Design of Everyday Things, revised and expanded edition, Basic Books, 2013; first edition 1988, <https://jnd.org/the-design-of-everyday-things-revised-and-expanded/>
2. ISO 9241-11:2018, "Usability: Definitions and concepts", quoted by the National Institute of Standards and Technology, <https://csrc.nist.gov/glossary/term/usability>
3. Ivan Edward Sutherland: "Sketchpad: A man-machine graphical communication system", dissertation, Massachusetts Institute of Technology, January 1963, <https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-574.html>
4. Engineering and Technology History Wiki, "Milestones: Invention of SRI's Computer Mouse, 1961-1968", <https://ethw.org/Milestones:Invention_of_SRI%27s_Computer_Mouse,_1961-1968>
5. Computer History Museum: "Net@50: Did Engelbart's 'Mother of All Demos' Launch the Connected World?", <https://computerhistory.org/blog/net-50-did-engelbart-s-mother-of-all-demos-launch-the-connected-world/>
6. IEEE Spectrum: "Of Modes and Men", 1 August 2005, <https://spectrum.ieee.org/of-modes-and-men>
7. Larry Tesler: "A Personal History of Modeless Text Editing and Cut/Copy-Paste", interactions, July and August 2012, <https://interactions.acm.org/archive/view/july-august-2012/a-personal-history-of-modeless-text-editing-and-cut-copy-paste>
8. Simson Garfinkel: "Undo me!", Salon, 1 June 2000, about Jef Raskin: The Humane Interface, Addison-Wesley, 2000, <https://www.salon.com/2000/06/01/undo/>
9. Aza Raskin: "Never Use a Warning When you Mean Undo", A List Apart, 2007, <https://alistapart.com/article/neveruseawarning>
10. Jakob Nielsen: "Website Response Times", 20 June 2010, <https://www.nngroup.com/articles/website-response-times/>
11. Stuart K. Card, Thomas P. Moran, Allen Newell: "The Keystroke-Level Model for User Performance Time with Interactive Systems", Communications of the ACM, volume 23, number 7, July 1980, <https://iiif.library.cmu.edu/file/Newell_box00072_fld05094_doc0001/Newell_box00072_fld05094_doc0001.pdf>
12. David Kieras: "Using the Keystroke-Level Model to Estimate Execution Times", University of Michigan, 1993, <https://www.cs.umd.edu/~golbeck/INST631/KSM.pdf>
13. I. Scott MacKenzie: "Fitts' Law", 2018, with the original of 1954 and the forms of the formula, <https://www.yorku.ca/mack/hhci2018.html>
14. T. V. Raman: "Emacspeak: A Speech Interface", CHI 1996, <https://www.cs.cornell.edu/info/people/raman/publications/chi96-emacspeak/paper.html>
15. Jakob Nielsen: "Why You Only Need to Test with 5 Users", 18 March 2000, <https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/>
16. Laura Faulkner: "Beyond the five-user assumption: Benefits of increased sample sizes in usability testing", Behavior Research Methods, Instruments, & Computers 35, 2003, pages 379 to 383, <https://doi.org/10.3758/BF03195514>

Ines, the cook, the nursery and its children are invented.
