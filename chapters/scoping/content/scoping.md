# From the idea to the first version

**Learning goal:** After this chapter you can cut an idea down to a first version that is finished in days and answers a question.

**Prerequisites:** chapter @design, and your folder `aimee` with the folder `collection`. An AI assistant of your choice is useful. Without one, you work with the answers printed here.

> **Tested with:** The searches were run on Ubuntu 26.04 LTS with Python 3.14.4 and Go 1.26.8, with Aimee's command line in its state from chapter @coding-with-ai. The answers of the AI are real. They come from Qwen3 4B Instruct 2507, a small model that ran on the test machine with llama.cpp 8681 on 29 December 2026, on four processor cores without a graphics card, at the setting that varies least (temperature 0). Each request was sent once. No rented AI service was tried out, and neither were macOS, Windows and the finished program named under "Build or take".

## The idea that never got finished: why small wins

Four families take turns driving their children to swimming practice. Every Tuesday at half past four, the same message goes around: "Who drives today?" Selma, who can program, has an idea in October. An app!

By Christmas, the app has a login with three kinds of roles. In January it draws routes on a map, and in February the logo gets a small wave. In March the season ends. The app can do a great deal, except say who drives on Tuesday. That part was going to be easy, so it could wait.

Nothing in this story is badly programmed. Selma built the parts in the order in which they were interesting. Nobody could use any of it before all of it was there, so nobody could say that the map was not needed.

The cure is an hour with a sheet of paper before you build. Selma worked alone, so nobody asked what the wave was for, and it cost evenings that were scarce. An AI would have built the map and the login in an afternoon instead of a month. That makes it worse: more useless things get built, and each of them still has to be checked, repaired and explained.

Aimee stands at such a point. It has a database, a login and a search page, and now it is to answer questions. This chapter cuts that idea to size, and you do the same with one of your own.

## For whom, and what for? Requirements

"Aimee answers questions about my notes." This is a wish, and everybody imagines something else under it. To build from it, you need three answers: Who is it for? In which situation do they reach for it? What do they have in their hands afterwards?

The second question is easily skipped. Ryan Singer, who described how the company Basecamp plans its products, tells of a customer who asked for a calendar. Instead of asking what it should look like, the team asked when she had wanted one. She had been working from home and had to drive to the office to see which meeting room was free, because the calendar was on a wall there [1]. Seeing free rooms is a much smaller thing than a calendar.

So look at the situation before you plan the solution. What happens today when somebody asks Aimee something? Take a question from `questions.tsv` in the collection and type it as a person would say it. Predict the result:

```console {os="Linux, macOS"}
$ python3 aimee.py --notes collection search "What does Jana want for flowers?"
No note has "what". Searching for "that".
No note has "want". Searching for "wants".
Found: 0
$ python3 aimee.py --notes collection search jana tulips
2026-02-14-flowers.txt: Flowers
Found: 1
```

The search finds only notes that contain *all* the words. To get the tulips, you have to type "tulips", and then you hardly need the note any more. We did this with all twenty questions, once with the words that the file suggests for a word search, and once with the question as it stands:

| Typed in | All the right notes | Only some of them | Nothing |
|---|---|---|---|
| the suggested words | 17 | 2 | 1 |
| the whole question | 0 | 0 | 20 |

The suggested words come from somebody who knew the notes. The people who need Aimee are in the second row. That zero tells you what to build next.

Now the wish can be turned into requirements. A **requirement** is a statement about what a program must do or be, written so that somebody can check whether it holds. An acceptance criterion, as in chapter @coding-with-ai, does the same for a single function.

| Wish | Requirement |
|---|---|
| It understands me. | A question in a whole sentence finds the right note. |
| It is reliable. | Each answer names the notes it comes from. |
| It makes nothing up. | If the notes do not say it, the answer is "I don't know". |
| It is private. | Nobody gets an answer from somebody else's notes, and no note leaves the computer. |
| It is quick. | The answer is there within 15 seconds. |

A requirement says nothing about the solution. "Aimee uses a vector database" is no requirement, because no user would notice if it were missing. It is a decision about how to build.

Fred Brooks wrote in 1987 that "the hardest single part of building a software system is deciding precisely what to build" [2]. An AI that writes the code leaves this part on your desk.

## The first useful version: a thin slice through everything

Where do you begin? The obvious way is to do each part properly before the next: first a perfect search, then a perfect connection to the model, then the page. Selma did it like that.

![On the left, five layers, page, service, search, model and notes, of which only the search is finished. On the right, a thin slice through all five layers, with two later slices beside it.](../images/first-cut.svg)
*Figure: Both sides took the same time. Only on the right can somebody try it and tell you what is wrong.*

The slice on the right has little in every layer: a page with one field, a simple search, one request to a model. But it goes all the way through. If two parts do not fit together, or nobody wants the answer, you find out in the first week.

A first version of this kind is called a **minimum viable product**, MVP for short: the smallest version that is already of use to somebody and shows you whether the idea is right. Eric Ries described it in 2009 for young companies, as the version "which allows a team to collect the maximum amount of validated learning about customers with the least effort" [3]. Both halves of the name count:

- *Minimum:* if you can leave a part out and the question is still answered, it does not belong in.
- *Viable:* it lives. Somebody really uses it.

Ries himself limits the idea in the same text: whoever only meets a clear need of their own does not need an MVP, because it is extra work [3]. For a tool of your own, you can ask the customer at breakfast. The slice is useful even then.

### A prototype for the riskiest question

Every plan has one assumption on which all the rest stands. Here it is that a small model on an ordinary computer can answer questions from our notes, and admits it when it cannot. Test that first, before you write a line of code.

This is the job of a **prototype**: something quickly put together that answers one question and is thrown away afterwards. Ours consists of a text file and a chat window. First put all notes into one file, each under its name:

```console {os="Linux, macOS"}
$ tail -n +1 collection/2026* > all.txt
```

**Windows:** Copy ten notes into one text by hand, each under the name of its file. That is enough for a prototype.

Then paste this into an assistant, with the content of `all.txt` in the middle:

```text
Here are my notes, each under the name of its file.
(all notes)
Answer the question from these notes only. Name the file you used.
If the notes do not say it, answer: I don't know.

Question: Where was that place with the terrace by the water?
```

> **Careful:** With a rented assistant, everything in this text goes to its provider. Use the invented collection and not your own notes.

Our small model answered:

```text
File used: 2026-05-14-beer-garden.txt

Answer: The place with the terrace by the river is the beer garden by the
river, where they sat under the chestnut trees.
```

The note contains neither "terrace" nor "water". We asked all twenty questions, each on its own, and added five that the notes cannot answer, such as "Where is my umbrella?" The result:

| What we looked at | Result |
|---|---|
| names a right note | 18 of 20 |
| says "I don't know" when the notes do not say it | 5 of 5 |
| says "I don't know" although a note has the answer | 1 of 20, about the broken internet |
| names a file that does not exist | 1 of 20: `2026-02-25-winter-terrace.txt`, which is really from January |
| names only the file, without an answer | 6 of 20 |
| time for the first answer | 54 seconds, 49 of them for reading the notes. The program keeps what it has read, so the later ones were faster |

From 0 to 18, without a program. The idea holds, and the prototype has told us more than that:

- *The name of a source can be invented.* Ordinary code has to compare it with the names of the notes that were sent.
- *The request was not exact enough.* It never asked for a sentence, so six times none came.
- *Reading takes the time.* With ten times as many notes, expect about ten times as long. So the model may get only a few notes, and something has to choose them. That is the search, and today it fails at whole questions.

We tried the second point at once, with five notes about sitting outside. The answer came after 6 seconds, and it was "I don't know". The beer garden was among the five. So the search can do its work, and the model can still miss it. The first version therefore always shows the names of the notes that the model got, whatever it says.

A paste into a window is easily thrown away. A prototype that is a program and somehow works is harder to part with. It has no tests and does not know what a login is, and if you keep it, you keep that too.

Barry Boehm made a whole method out of this in 1988, the *spiral model*. Each round begins with the question of what could go wrong, and the greatest risk decides what is built next, not the document that happens to come next in the plan [4]. The prototype is one of its tools.

### Iterations: which slice comes next?

An **iteration** is one round of building, trying out and deciding what comes next. At the end of each one stands something that can be used. Brooks passes on the advice of Harlan Mills from 1971: a system should first be made to run, even if it does nothing useful yet, and then be fleshed out bit by bit [2]. We ask for a little more: it should be useful to somebody each time.

The prototype has told us the order. Without a search that understands whole questions, there is nothing to hand to the model:

| Iteration | Afterwards you can | Chapter |
|---|---|---|
| 1. Find | type a whole question and get the right note | @semantic-search |
| 2. Answer | get one or two sentences with their sources, or "I don't know" | @answers-with-sources |
| 3. Pass on | let other assistants search in your notes, read-only | @ai-agents |

The first two together are our first version. If you ran out of evenings after the first one, you would still have a better Aimee than today. Check that with every plan: after each line of the table, somebody must have something in their hands.

In February 2001, seventeen developers met in a ski lodge in Utah, among them Kent Beck, Ward Cunningham, Martin Fowler and Robert C. Martin, all of whom you know from this book. They were looking for an alternative to heavy procedures in which the documents came first. The *Agile Manifesto* came out of it, with four sentences such as "Working software over comprehensive documentation" and "Responding to change over following a plan" [5]. *Over* does not mean *instead of*. Today "agile" often stands for meetings and tools, and you need neither to follow the thought: show something that works, listen, and change the plan.

## What you leave out on purpose

How long may the first version take? Singer turns the usual order around. An *estimate* starts with a design and ends with a number. An *appetite* starts with a number: this much time the idea is worth to me, and now I look for a design that fits into it [1].

For Aimee, let it be five evenings. Now strike out until it fits. For each part, ask whether the question would stay without an answer if this part were missing. Selma's map would not have survived that. What does survive fits on one sheet:

```text
Idea: Aimee answers questions about my notes.
For whom: me, and the three people who have a login.
Situation: I remember that a note exists, but not its words.
Question it answers: "Where was that place with the terrace by the water?"
Result: one or two sentences and the names of the notes they come from,
  or "I don't know".
Time: five evenings. After that I use it or I stop.
Slice: search page, search by meaning, the five best notes to a language
  model on my own computer, answer with sources.
Already there: a service in Go with a database, a login and a word search.
Not now: chat with memory, phone app, speech, reminders, writing notes.
Success: 15 of my 20 test questions name the right note. Today: 0.
```

The line "Not now" hurts, and it does the most work. What you leave out silently comes back at midnight and says it would only take an hour. So give each thing a reason, and a condition under which it may return:

| Not now | Why it can wait | It returns when |
|---|---|---|
| chat with memory | each question can stand on its own | you catch yourself typing the same question again with half a sentence added |
| phone app, speech | the search page also opens in the browser of a phone | somebody uses it there and complains |
| reminders for dates | that is a second idea, with a question of its own | after iteration 3, where an agent builds them |
| the model writes or deletes notes | a mistake would then cost you a note | hardly ever, and only with a person who confirms it |

### Leave out data too

Suppose you want to know what people ask, so Aimee keeps each question with the name and the time. After a year you own a list of what three people were worried about and at what hour.

For data about people, leaving out can also be a duty. The data protection law of the European Union has seven principles for it. One of them demands that personal data be "adequate, relevant and limited to what is necessary in relation to the purposes for which they are processed" [6]. So name the purpose first, and then see which data it needs. That is useful even where the law does not apply (and this is no legal advice):

| Data | Needed for the answer? | Decision |
|---|---|---|
| all notes of a person, sent to the model | no, a few are enough | at most five, and only from this person |
| the question, and who asked it | only until it is answered | not stored |
| how many questions got an answer | no, but for judging the first version | a number, without name and text |

What you do not have, nobody can steal, and you never have to delete it. The Security Book goes through all seven principles for an office in the chapter ["Data Protection in the Office"](https://github.com/rbe/security-book/blob/main/chapters/data-protection/content/data-protection.md).

## Build or take

Start with the uncomfortable question: has somebody already built the whole idea? Yes. AnythingLLM, for example, lets you chat with your documents, runs with a model on your own computer, shows its sources and, in one of its versions, knows several users. Its license, MIT, allows nearly everything. So say its pages [7]. If you simply want answers from your notes by tonight, install such a program and close this chapter.

You build all the same, because you want to understand how it works. That is a good reason. Say it aloud, because it leads to other decisions than "I need it by Friday". Selma needed it by Tuesday.

Then go through the parts:

| Part | Decision | Reason |
|---|---|---|
| language model | take | nobody trains one in five evenings, and there are free ones |
| the program that runs it | take | it is the same for everybody |
| turning texts into numbers that can be compared | take a finished model, with a small service around it in Python | the usual tools for such models come as Python packages |
| comparing these numbers | build, in Rust | a short loop that has to be fast, and you see what happens in it |
| a special database for them | leave out | the one we have can store them, and at first there are few |
| choosing the notes, checking the sources, who may see what | build, in Go | these are our own rules, in the service that already has the login |

In short: take what is the same for everybody, and build what makes your program yours. Each part that you take brings its own faults, updates and conditions, so keep it behind a narrow interface, as in chapter @design. Then a rented model can later replace the local one, and only one module notices.

The language is part of the decision. Here each one stands where its tools or its strengths save evenings. If in doubt, take the one that you know well: a new language and a new idea at the same time are two projects.

## Let the AI argue against you

The sheet looks good to you, but you wrote it. You need somebody who disagrees, and on a Sunday evening that can be an AI. First the obvious way, with the sheet below it:

```text
I want to add this to my notes program Aimee. Is this a good idea?
```

The model is enthusiastic:

```text
Yes, **this is a very good idea** — not just for your notes program *Aimee*,
but as a thoughtful, practical, and user-centered experiment in personal
knowledge management.
...
You're not adding chat, speech, or reminders — just *meaning-based search*.
That keeps the scope focused and avoids feature bloat. You're solving a
specific, high-impact problem with minimal complexity.
```

Chapter @ai-as-tutor called this sycophancy: the model says what pleases you. It repeats your own reasons. Now ask for an opponent:

```text
Below is the plan for a small program. You are my opponent, not my helper.
Assume that six months from now nobody uses it.

1. Give the three most likely reasons, each with the line of the plan it
   attacks and a test of at most one hour that would show whether you are
   right.
2. Name one thing in the plan that I should strike out, and why.
3. Name one thing that I assume without saying so.

No praise, no new features, no summary. At most 200 words.
```

This request already takes the failure for granted, and only the reasons are missing. The same model gave this complete answer to the same sheet:

```text
1.
- **Overreliance on word search**: Line: "search by meaning." Test: Ask
  about a place with a terrace by the water—no exact match in notes. If it
  fails, the plan is flawed.
- **No context retention**: Line: "search page." Test: Ask about a place
  described in a note with no keywords. If it fails, context is lost.
- **Limited user base**: Line: "three people with login." Test: Remove one
  login; if answers drop, scalability fails.

2. Strike out "search by meaning"—it's vague, untestable, and prone to
   hallucination.

3. I assume that notes are semantically rich and contain enough detail to be
   retrievable by meaning alone.
```

A moment ago, search by meaning was the strength of the plan. Now it is the thing to strike out. The model has not changed its mind, because it never had an opinion about Aimee. It wrote what each request asked for. So the objections are no verdict either. Treat each as a claim, and check it:

| Objection | Check | What follows |
|---|---|---|
| relies on word search | wrong, the plan replaces it. The proposed test is good, and the prototype has done it | nothing |
| too few users | nonsense: four people are the purpose | nothing |
| "search by meaning" is untestable | wrong, twenty questions with known answers test it | nothing |
| "search by meaning" is vague | true: the sheet does not say what it means | the first iteration has to say it, and is measured on its own |
| notes contain enough detail | true, and we had not noticed that we assumed it | see below |

The answer has given us two useful points in a few minutes. The last one goes deep. The note about the passport says when it expires, and it does not say whose passport it is. No search and no model can find what nobody wrote down. So for every miss, ask first whether the notes had the answer at all.

> **Remember:** Ask an AI for the reasons against your idea and for a test of each one. The verdict comes from the tests and from you.

Then show the sheet to somebody who would use the thing, and ask when they last looked for a note and what they did. "Would you use this?" is a poor question. Friends say yes to it, much like the model.

## How you know it worked

Five evenings have passed, and Aimee answers. Is it good? By then you are a poor judge, because you have put five evenings into it. So decide now what counts as good.

A **success metric** is a number that you choose before you build, together with the value from which on you call the thing a success. It needs three details:

| Detail | For Aimee |
|---|---|
| How is it measured? | the twenty questions of the collection, typed as they stand; it counts when a right note is named first |
| What is it today? | 0 of 20 |
| From where on is it a success? | 15 of 20 |

Fifteen is our choice: with three right answers out of four, you would ask again. If only right answers count, the best strategy is always to guess. So put a counter-check beside the first number: of the five questions that the notes cannot answer, all five must get "I don't know". The prototype managed that, and the first version may not be worse.

And measure the two halves separately. Did the search find the right note? Did the answer say the right thing? With the beer garden, the note was there, and the model did not recognize it.

Whether it is *used* is a different question, and for that you need a date. Two weeks after the last evening, look at how often somebody asked. Decide today what follows:

- Used, and the numbers are good: plan the next iteration.
- Used, although the numbers are poor: the need is real. Improve what exists before you add anything.
- Good numbers, and nobody asks: talk to the people. A phone app will not change their minds.

In the third case, stopping is a result too. You have lost five evenings and know something. Selma lost a winter.

## Exercise: strike out until it fits a weekend

Now your own idea. Keep the sheet that comes out of it: in chapter @one-weekend at the end of the book, you build it and compare.

### Part A: the sheet (20 minutes)

Fill in the lines of Aimee's sheet for your idea, on one page. In the line "Question it answers", write down a real question of a real person, word for word.

Then write down how this person gets by today: how long it takes, how often it goes wrong. This is the value "today" for your success metric.

### Part B: strike out (20 minutes)

The time is one weekend, 16 hours at most. List every part that you would have to build, and put your hours beside each one. Then double them, because of the things that you have forgotten.

Now go through the list. Would the question stay without an answer if this part were missing? If not, move it to "Not now" with a condition for its return. For the rest, write "build" or "take". Stop when the doubled hours fit.

### Part C: the opponent (15 minutes)

Give the sheet to an AI, with the request from this chapter. Leave out names and everything that must not leave your house. Make a table of its objections as we did. Refute at least one with a reason, and add at least one unspoken assumption to the sheet.

### Part D: the riskiest assumption (30 minutes)

Which assumption would make everything else useless if it were wrong? Test it today, without programming: with paper, a chat window, a spreadsheet, or a phone call to the person from Part A.

<details>
<summary>Hints for the solution</summary>

Selma's sheet could have looked like this in October:

```text
Idea: Everybody knows who drives to swimming practice.
For whom: four families.
Situation: Tuesday, about four o'clock, on the phone.
Question it answers: "Who drives today?"
Result: one name.
Time: one weekend.
Slice: one web page with the next eight Tuesdays and a name beside each.
  Click on the name to change it.
Not now: login (one secret link is enough for four families and first
  names), map, notifications, other sports, logo.
Success: for four weeks, nobody asks "Who drives?" in the chat.
  Today: every week.
```

**Strike out.** The login goes first, though not in every project: here, the worst case is that a stranger changes a name. For Aimee's notes, it would be unthinkable. Ask what could happen, and do not strike out protection merely because it is work.

**The riskiest assumption.** Will four families look at a page instead of writing in the chat? A shared spreadsheet answers that this very Tuesday. If it works, Selma may find that the spreadsheet *is* the finished product. Annoying for somebody who wanted to program, and the best result for everybody else.

</details>

### How to check your solution

- Somebody who does not know your idea reads the sheet and tells you in one sentence who gets what from it.
- Doubled, the hours of the parts marked "build" and "take" add up to 16 or fewer.
- Counter-check: cover one part that is marked "build". If the question still gets an answer, this part was too much.
- The test from Part D could have ended the idea. If no result could have done that, it was no test.

Then put one more note into your own folder of notes, with `python3 aimee.py add ...`: what has surprised you while striking out? In chapter @one-weekend you build the idea, and Aimee looks up what you wrote.

## Summary

- Begin with a person, a situation and a question. A wish becomes a requirement when somebody can check it.
- Build a thin slice through all layers. A single finished layer helps nobody.
- A prototype tests the riskiest assumption and is then thrown away. An MVP stays and grows, one iteration at a time.
- Fix the time and let the contents shrink. Write down what you leave out, and when it may return. That holds for data as well.
- An AI defends and attacks the same plan with equal confidence. Ask it for objections, and check each one.
- Choose the success metric before you build, with today's value and a counter-number.

The swimming season starts again in October. Selma has sent around a link to a table with eight rows. The logo with the wave stands above it. That much had to be allowed.

### Review questions

1. "The program should be user-friendly." Why is this no requirement, and what could you write instead?
2. What is the difference between a prototype and a minimum viable product, and why is it dangerous to mix them up?
3. An AI calls your plan excellent. What have you learned about the plan?
4. On Saturday evening of your one weekend, you have a perfect database and nothing else. What was wrong with the plan?
5. Aimee names the right note for 19 of 20 questions. Why is this number alone not enough?

<details>
<summary>Answers</summary>

1. Nobody can check it. For example: "Somebody who sees the page for the first time finds the note about the bins in under a minute, without help."
2. The prototype answers a question and is thrown away, so it may lack tests and protection. An MVP is really used and grows. If a prototype slips into use, what it lacks goes with it.
3. Nothing. With another request, the same model attacks the same plan. Only objections that you can test are useful.
4. It finished one layer instead of a slice through all of them. Nobody can try anything yet.
5. An Aimee that always guesses could reach 19 too. The number says nothing about questions that the notes cannot answer, or about whether anybody uses it.

</details>

### New terms

requirement, minimum viable product, prototype, iteration, success metric. Short explanations are in the glossary (chapter @glossary).

### What comes next

The sheet contains the words "a language model on my own computer" as if that were a part like any other. It found the beer garden without the word "terrace", missed it at the second try, and invented the date of a file. Before we build on such a thing, we open it up. In chapter @understanding-ai, you build a tiny one yourself, and afterwards you can predict where the large ones go wrong.

## Sources {-}

1. Ryan Singer: Shape Up, Basecamp, chapter "Set Boundaries", <https://basecamp.com/shapeup/1.2-chapter-03>
2. Frederick P. Brooks: "No Silver Bullet: Essence and Accidents of Software Engineering", IEEE Computer 20, April 1987, pages 10 to 19, <https://www.cgl.ucsf.edu/Outreach/pc204/NoSilverBullet>
3. Eric Ries: "Minimum Viable Product: a guide", 3 August 2009, <http://www.startuplessonslearned.com/2009/08/minimum-viable-product-guide.html>
4. Barry W. Boehm: "A Spiral Model of Software Development and Enhancement", IEEE Computer, May 1988, <https://faculty.washington.edu/hazeline/misc/reserve/boehm_spiralmodel.pdf>
5. "Manifesto for Agile Software Development", 2001, <https://agilemanifesto.org/>, with the history by Jim Highsmith, <https://agilemanifesto.org/history.html>
6. Regulation (EU) 2016/679 (General Data Protection Regulation), article 5(1)(c), text as adopted, <https://www.legislation.gov.uk/eur/2016/679/article/5/adopted>
7. AnythingLLM, README and license, as of 29 December 2026, <https://github.com/Mintplex-Labs/anything-llm>

Selma, the four families and all notes are invented. The answers of the model are not.
