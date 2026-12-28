# Declarative and logic programming: say what you want

**Learning goal:** After this chapter you can express a task as a description of the result instead of a series of steps, and say what is given up for it.

**Prerequisites:** the chapter "Programming styles: imperative, object-oriented, functional". From chapter @algorithms you need the idea that work can grow with the square of the data. This chapter does not touch your folder `aimee`.

> **Tested with:** Every program, question and output in this chapter was run on Ubuntu 26.04 LTS with SQLite 3.46.1, SWI-Prolog 9.2.9 and Python 3.14.4, all from the packages of Ubuntu. The times come from one machine with an Intel Xeon processor at 2.1 GHz and vary from run to run. The steps for macOS and Windows are taken from the pages of the makers and were not tried out. State: December 2026.

## Not how, but what: the declarative style

Tilda runs a small workshop and sends two helpers to the hardware store. The first one gets directions: third aisle, left side, second shelf from the bottom, the blue box. The second one gets a slip of paper: "wood screws, 4 by 40 millimeters, stainless, 200 of them".

The store rearranged its shelves last week. The first helper follows every step correctly and brings back 200 curtain hooks. The second one brings the screws, but only after an hour, by way of three counters and the other branch. Nothing on the slip said that it was urgent.

Up to now, your programs have been directions. This one finds out which notes belong together. To keep it small, somebody has already read some notes of the collection and written down what each one mentions. Two notes are related if they mention the same topic. Take `related.py` from the folder `declarative` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). It begins with the data:

```python {file=related.py}
mentions = [
    ("heating", "valve"), ("heating", "cellar"), ("heating", "paint"),
    ("main_valve", "valve"), ("hall_paint", "paint"), ("hall_paint", "cellar"),
    ("winter_terrace", "terrace"), ("terrace_boards", "terrace"),
    ("roof_cafe", "terrace"), ("roof_cafe", "library"),
    ("library_card", "library"), ("flowers", "jana"), ("books", "jana"),
]
```

Then come the steps:

```python {file=related.py}
def related(mentions):
    notes_with = {}
    for note, topic in mentions:
        if topic not in notes_with:
            notes_with[topic] = []
        notes_with[topic].append(note)

    pairs = set()
    for notes in notes_with.values():
        for first in notes:
            for second in notes:
                if first < second:
                    pairs.add((first, second))
    return sorted(pairs)
```

The function collects the notes of each topic and then pairs them. `first < second` compares the names by the alphabet. It keeps a note from being paired with itself, and each pair from appearing in both directions. The set drops doubles. Which two notes will share more than one topic? Look at the data before you run it:

```console {os=all}
$ python3 related.py
books|flowers
hall_paint|heating
heating|main_valve
library_card|roof_cafe
roof_cafe|terrace_boards
roof_cafe|winter_terrace
terrace_boards|winter_terrace
```

The note about the heating and the one about the paint share the cellar *and* the paint.

Now read the program again and look for the sentence "two notes are related if they mention the same topic". It is not there. What you find are a map, a set and three nested loops, and you have to work out the sentence from them. That is the usual state of a program in steps: it says how, and the reader guesses what for.

**Declarative programming** turns this around. The program describes the result, and other software finds the steps that lead there. The imperative style of the chapter before is the opposite end.

![On the left, the description: two notes are related if they mention the same topic and are not the same note. SQLite or Prolog finds the steps. On the right, the five steps of the Python program. Both lead to the same seven pairs.](../images/what-and-how.svg)
*Figure: The five steps on the right are your work. On the left, a program that others wrote chooses its own, and the dashed box does not say which.*

You have already used small pieces of this style. `sorted(names)` says "in order" and keeps the way to itself. A type hint describes what may go in. `filter` from the functional style names a condition, but the walk through the list is still your decision. Two languages go further and are built on the idea: SQL and Prolog.

It pays off in two situations. If you work alone, the shortest program to look after is the one whose steps you never had to write. If you work with an AI, you do nothing else all day: a request describes a result and leaves the way to somebody else. This chapter uses languages in which such a description has exactly one meaning. A request in English does not have this advantage, and we will come back to that.

## A first query in SQL

**SQL**, the "Structured Query Language", is the language of databases. A whole chapter in part II deals with it. Here you need one table and one question.

We use SQLite, a database that is a single program and needs no server.

**Linux:** On Ubuntu, one command installs it together with SWI-Prolog, which the next section needs:

```console {os=Linux}
$ sudo apt install sqlite3 swi-prolog-nox
```

**macOS:** Type `sqlite3 --version` first, because it may be there already. If not, sqlite.org has a ZIP file named `sqlite-tools-osx` with the program in it [1]. The same page says how to allow its start, since it is not signed.

**Windows:** sqlite.org has a ZIP file named `sqlite-tools-win` [1]. Unpack `sqlite3.exe` into the folder with the programs of this chapter, and write `.\sqlite3` where the text says `sqlite3`.

The file `related.sql` first makes a table and fills it. A *table* has named columns, and each line of data is a *row*. `TEXT` is the type of a column:

```sql {file=related.sql}
CREATE TABLE mentions (note TEXT, topic TEXT);

INSERT INTO mentions VALUES
    ('heating', 'valve'),
    ('heating', 'cellar'),
    ('heating', 'paint'),
```

Ten more rows follow, the same as in Python. Lines that start with `--` are comments. The command below reads the file and stays open, so that you can ask questions. The database lives only in memory and is gone when you leave:

```console {os=all}
$ sqlite3 -init related.sql
```

The seven pairs appear, because the file ends with that question. We get to it in a moment. At the prompt `sqlite>`, begin with something smaller:

```sql
SELECT note FROM mentions WHERE topic = 'terrace';
```

Read it aloud: select the note from the rows in `mentions` where the topic is "terrace". Do not forget the semicolon, for without it SQLite waits for the rest of the sentence. The answer:

```text
winter_terrace
terrace_boards
roof_cafe
```

This is a **query**: a question to a collection of data that describes the wanted answer. It has no loop, no list that grows, no `if`. Nothing in it says whether SQLite reads the table from the front, from the back or not at all.

Now the pairs. This is the end of the file:

```sql {file=related.sql}
-- Two notes are related if they mention the same topic.
SELECT DISTINCT a.note, b.note
FROM mentions AS a JOIN mentions AS b ON a.topic = b.topic
WHERE a.note < b.note
ORDER BY a.note, b.note;
```

| Part | What it says about the result |
|---|---|
| `FROM mentions AS a JOIN mentions AS b` | Each row of the result is made of two rows of the table. We call them `a` and `b`. |
| `ON a.topic = b.topic` | The two have the same topic. |
| `WHERE a.note < b.note` | The names are in alphabetical order, so no note meets itself and no pair comes twice in reverse. |
| `SELECT DISTINCT a.note, b.note` | Only the two names are shown, and equal rows only once. |
| `ORDER BY a.note, b.note` | The rows are sorted by the first name, then by the second. |

The table is used twice, as if there were two copies side by side. `JOIN` puts rows together, and the chapter about databases explains it properly.

Every line is a condition for the result. You can check each one without imagining a program that runs. Take one away, and a different result is described. What will happen without `DISTINCT` and without `ORDER BY`? Write it down, then try it:

```sql
SELECT a.note, b.note
FROM mentions AS a JOIN mentions AS b ON a.topic = b.topic
WHERE a.note < b.note;
```

```text
heating|main_valve
hall_paint|heating
hall_paint|heating
terrace_boards|winter_terrace
roof_cafe|terrace_boards
roof_cafe|winter_terrace
library_card|roof_cafe
books|flowers
```

`hall_paint|heating` comes twice, once for the cellar and once for the paint. And the order has changed. You did not ask for one, so you got one that suited SQLite. Its manual calls the order without `ORDER BY` undefined [2]. It may look sensible for years and change with the next version.

> **Careful:** In a description, whatever you leave out is not "as usual". It is open.

Leave with `.quit`. The proof that both programs solve the same task is easy to get. This command runs the file and ends, and its seven lines must be those of `related.py`:

```console {os=all}
$ sqlite3 :memory: ".read related.sql"
```

## Logic programming: facts and rules in Prolog

SQL describes a result. Prolog describes a small world and lets you ask about it. Alain Colmerauer and Philippe Roussel completed the first version in Marseille in 1972. They wanted to talk to a machine in human language, and the work of Robert Kowalski showed how logic can run as a program [3]. More than fifty years later, people talk to machines in human language, by quite another way.

We use SWI-Prolog. On Ubuntu, you installed it in the last section.

**macOS and Windows:** swi-prolog.org has an installer for each system [4]. On Windows, a double click on `related.pl` starts Prolog and loads the file [5]. If the command `swipl` is not found on macOS, start the installed app and load the file with `consult('/path/to/related.pl').`, with the real path in the quotes.

### Facts

`related.pl` begins with what is known. These are the first three of thirteen lines:

```prolog {file=related.pl}
mentions(heating, valve).
mentions(heating, cellar).
mentions(heating, paint).
```

Each line is a **fact**: a statement that the program takes as true without a reason. The first one says that the note about the heating mentions a valve. The full stop ends it, as in a sentence. What `mentions` means and which of the two is the note is your decision. Prolog only sees a name with two values.

Names in lower case are fixed values. A word that starts with a capital letter is a *variable*, a place still to be filled. So `jana` is written in lower case here, even if Jana minds.

Start Prolog with the file. It greets you with a few lines and waits at its prompt `?-`, with a number in front of it that we leave out:

```console {os=all}
$ swipl related.pl
```

Ask what the heating note mentions. Prolog shows one answer and waits. Press `;` for the next one, or Enter if you have seen enough:

```prolog
?- mentions(heating, What).
What = valve ;
What = cellar ;
What = paint.
```

Which notes mention a valve? The variable moves to the other place:

```prolog
?- mentions(Who, valve).
Who = heating ;
Who = main_valve.
```

Without a variable, the question becomes yes or no: `mentions(heating, library).` gives `false.`

A function in Python has a fixed direction, from the parameters to the return value. For these three questions you would write three functions. In Prolog, the same facts answer in every direction.

`halt.` ends Prolog. If the prompt becomes `|`, the full stop is missing: type it and press Enter.

### Rules

One sentence is still missing, and here it is:

```prolog {file=related.pl}
% Two notes are related if they mention the same topic.
related(A, B) :-
    mentions(A, Topic),
    mentions(B, Topic),
    A \= B.
```

This is a **rule**: a statement that is true if its conditions are true. Read `:-` as "if" and each comma as "and": A and B are related *if* A mentions a topic *and* B mentions the same topic *and* A is not B. The percent sign starts a comment, and `\=` means "is different from".

The sameness of the topic is said by using one name twice. `Topic` may stand for anything, but within one rule it stands for one thing.

Two notes are related to the heating. How many answers do you expect?

```prolog
?- related(heating, Other).
Other = main_valve ;
Other = hall_paint ;
Other = hall_paint.
```

There are three, for there are three reasons: the valve, the cellar, the paint. Prolog gives an answer for each way to prove it. SQL behaved the same until you wrote `DISTINCT`.

Programming with facts, rules and questions is called **logic programming**. A program is a collection of statements, and running it means looking for a proof. You can use a rule like any fact, in every direction: `related(A, B).` lists all pairs, `related(flowers, books).` checks one of them.

After a last answer, Prolog sometimes prints `false.` It means "no more", not "that was wrong". You also see it when you press `;` after a `true`.

### Unification: making two sides equal

How does Prolog notice that the question `mentions(heating, What)` fits the fact `mentions(heating, valve)`? It asks what the variables have to be so that both sides become the same. This is called **unification**. You can do it by hand with `=`, and this time there are variables on both sides:

```prolog
?- mentions(heating, T) = mentions(N, valve).
T = valve,
N = heating.
```

Try these two in your head first:

```prolog
?- mentions(heating, T) = mentions(flowers, T).
false.

?- mentions(X, X) = mentions(heating, valve).
false.
```

In the first, `heating` and `flowers` are two different fixed values, and no choice of `T` changes that. In the second, `X` would have to be two things at once.

The sign `=` means three different things in this chapter. In Python, it puts a value under a name, from right to left. In SQL, it compares two known values. In Prolog, it makes two sides equal if that is possible, and fills gaps on either side. The `match` of Python and Rust, which you know from chapter @types, is a relative: it fits a value to a pattern, but only the pattern may have gaps.

## Who finds the way?

You wrote no steps, but the computer still carries out steps. Somebody has to choose them.

### SQLite makes a plan

In a database, this is the job of the **query planner**, the part that turns a query into an algorithm. SQLite's own manual says that for one statement there may be thousands of ways or more, all correct and not equally fast [6]. You can ask for the plan. Start `sqlite3 -init related.sql` again and put `EXPLAIN QUERY PLAN` in front of the question:

```sql
EXPLAIN QUERY PLAN
SELECT a.note, b.note
FROM mentions AS a JOIN mentions AS b ON a.topic = b.topic
WHERE a.note < b.note;
```

```text
QUERY PLAN
|--SCAN a
`--SEARCH b USING AUTOMATIC COVERING INDEX (topic=?)
```

`SCAN` means that every row is visited. `SEARCH` means that only the matching ones are [7]. So SQLite walks through the table once and builds an index by topic on its own, for this single query. An index is what you know from Aimee: a lookup from a word to its places. The Python program did something similar with its map `notes_with`. This time you did not have to think of it.

If the table grows or a new version of SQLite knows a better way, the plan changes and your query stays as it is. The helper with the slip of paper does not care where the shelves are.

### Prolog searches, and turns back

Prolog has a simpler method and always the same one. It takes the facts and rules from top to bottom and the conditions of a rule from left to right. If a condition cannot be met, or if you ask for another answer, it goes back to the last place where it had a choice and tries the next possibility. That is called **backtracking**.

![A tree with the question related(heating, Other) at the top. Below it are the topics valve, cellar and paint, and under each topic the notes that mention it. The note heating is crossed out three times. main_valve remains once and hall_paint twice.](../images/search-tree.svg)
*Figure: Prolog walks through the tree from left to right. At a red cross, the condition `A \= B` failed, and Prolog turned back.*

Follow the first branch with your finger. `mentions(heating, Topic)` fits the first fact, so `Topic` is `valve`. `mentions(B, valve)` fits `heating` first. `heating \= heating` fails, so Prolog goes back and takes the next note with a valve, `main_valve`. That one is different: the first answer.

### A firewall reads what shall hold

Descriptions of this kind run in many places. A *firewall* decides which connections may enter a network. On OpenBSD, you tell it so in a file with rules such as "block everything" and "let in connections to port 22 from this network". Nobody writes down how each packet is to be examined. The rules say what shall hold, and the program `pf` sees to it.

The order still counts there: of all rules that match, the last one decides [8]. Swap two lines, and the same sentences describe another network. The chapter ["Setting up pf on OpenBSD"](https://github.com/rbe/security-book/blob/main/chapters/setting-up-pf/content/setting-up-pf.md) of the Security Book builds such a rule set. Its English edition is still being written, so for now you will find the German text there.

### Logic and control

In 1979, Robert Kowalski put the idea into a formula that became the title of an article: "Algorithm = Logic + Control" [9]. The *logic* says what is true of the result. The *control* says how it is used to get there. According to him, control only affects how efficient the algorithm is, so you can improve it without touching the meaning.

In your Python program, the two are mixed in every line. In SQL and Prolog, you write the logic, and most of the control comes with the software. Most of it, as the next section shows.

## What you give up

The second helper needed an hour. If you leave the way to somebody else, you give up several things, and it is good to know them before the evening on which you miss them.

### You no longer see what it costs

`slow.sql` makes a table with 5,000 invented rows and counts the pairs with the same topic. Then somebody has a sensible idea: capital letters should make no difference. So the condition becomes `lower(a.topic) = lower(b.topic)`. In this table, the answer stays the same. What about the time?

```console {os=all}
$ sqlite3 :memory: ".read slow.sql"
The topics as they are:
QUERY PLAN
|--SCAN a
`--SEARCH b USING AUTOMATIC COVERING INDEX (topic=?)
10000
Run Time: real 0.009 user 0.008898 sys 0.000000
In lower case:
QUERY PLAN
|--SCAN a
`--SCAN b
10000
Run Time: real 3.347 user 3.345959 sys 0.000000
```

From 9 milliseconds to more than 3 seconds, although only one word was added. The plan has the reason: `SCAN b` inside `SCAN a`. Every row now meets every other one, and that is 5,000 times 5,000 comparisons. With twice the rows it takes four times as long, as you know from chapter @algorithms. In Python, you would have written the second loop yourself and perhaps noticed it. Here, two queries that look alike hide two algorithms.

So sometimes you do prescribe the way. The file goes on with this line:

```sql {file=slow.sql}
CREATE INDEX by_topic ON mentions (lower(topic));
```

It makes a lasting index of the topics in lower case. The query stays as it was, down to the last letter:

```text
In lower case, with an index:
QUERY PLAN
|--SCAN a
`--SEARCH b USING INDEX by_topic (<expr>=?)
10000
Run Time: real 0.006 user 0.006592 sys 0.000000
```

You changed the control and left the logic alone. This is Kowalski's formula at work.

### The order can matter after all

In logic, "A and B" is the same as "B and A". In Prolog, it is not always so. Copy `related.pl` to `moved.pl` and move the line `A \= B` to the front. Mind the commas and the full stop:

```prolog
related(A, B) :-
    A \= B,
    mentions(A, Topic),
    mentions(B, Topic).
```

Start `swipl moved.pl` and ask again:

```prolog
?- related(heating, Other).
false.
```

Nothing is related to the heating any more. `\=` really asks: "Is it impossible to make the two sides equal?" At the front, `B` is still empty, and an empty variable can be made equal to anything. So the condition fails, and Prolog never reaches the facts. At the end of the rule, both names are known, and the question makes sense. To read a Prolog rule only as a sentence is a good start, but you also need to know the search.

### It may never end

The valve leads to the heating, and the heating to the paint. Could we follow such chains? `connected.pl` loads `related.pl` and describes them in two rules. Several rules with the same name mean "or":

```prolog {file=connected.pl}
connected(A, B) :- connected(A, Step), related(Step, B).
connected(A, B) :- related(A, B).
```

Two notes are connected if A is connected with some step in between that is related to B, or if they are related directly. As a sentence, that is right. Before you try it: with which condition does the search begin?

```prolog
?- connected(main_valve, Other).
ERROR: Stack limit (1.0Gb) exceeded
```

To prove `connected`, Prolog first has to prove `connected`, and so on. The recursion never reaches its end, and after some seconds and a gigabyte of memory it stops. More lines follow the message, with a question at the end. Press `a` for "abort".

A single line helps, in `connected_table.pl`:

```prolog {file=connected_table.pl}
:- table connected/2.
```

It asks Prolog to search differently for `connected`, the rule with two places: it keeps a table of the answers found so far, and a question that is already being worked on waits for them instead of starting again [10]. The two rules below it are unchanged.

```prolog
?- connected(main_valve, Other).
Other = heating ;
Other = main_valve ;
Other = hall_paint.
```

The order of your answers may differ. The price is memory for the table. And look at the second answer: the valve is connected with itself, by way of the heating and back. The description allows it, so it is in the result.

### Silence instead of an error

Ask for a note with a typing mistake:

```prolog
?- related(heatin, Other).
false.
```

Prolog's `false` means "I cannot prove it from what I have". This can be because it is not so, because a fact is missing, or because you misspelled a word. The three look the same. In SQL, `WHERE topic = 'terace'` finds nothing in the same quiet way. Only a wrong *name* is reported, `topc` as a missing column and `relatd` as an unknown rule.

That is why you begin with a question whose answer you know, even here. A description can be wrong too, and it fails politely.

### When to prescribe the way after all

| Describe the result | Prescribe the steps |
|---|---|
| The software knows good ways: search, sort, combine, check rules | Nobody has built such software for your task |
| The result counts, and any order of the steps will do | The order is part of the task: first save, then delete |
| The conditions change often | A time limit must be kept, and you have to know every step |
| You can test the result | You need to follow in detail how it came about |

Most programs do both. The steps are in Python or Go, and the questions to the data in SQL. Aimee will look like that in part II.

### A request to an AI is a description too

"Find the notes that belong together" is a perfectly declarative sentence. It says what and leaves out how. Compare it with the other two:

| | SQL or Prolog | Request to an AI |
|---|---|---|
| Who finds the way | a planner or a search with known rules | a language model |
| What the words mean | fixed by the language | guessed from the context |
| What you left out | open, and the manual says so | filled in, and nobody tells you with what |
| The same request again | the same result, except for an order you left open | perhaps another result |

"Belong together" could mean the same topic, the same week or the same person. Prolog forced you to decide this before it answered at all. An AI answers at once and has decided for you.

You can carry over the habit. Write the request as conditions that can be checked, one per line, as in `related.sql`: the same topic, no note with itself, every pair once, sorted by name. Whatever is not on the slip is left to the helper.

## Exercise: rules about related notes

You will need an editor and SWI-Prolog. Copy `related.pl` to `my_rules.pl`. Two more notes join: the beer garden takes only cash, and the bank has a machine that works at night. The connection between them is what one needs and the other has.

### Part A: write three rules (20 minutes)

Add these facts. Put the first two directly below the other `mentions`, because Prolog wants all facts with the same name together:

```prolog
mentions(beer_garden, outside).
mentions(wine_bar, yard).

kind_of(terrace, outside).
kind_of(yard, outside).

needs(beer_garden, cash).
offers(bank, cash).
```

A terrace is a kind of place outside, and so is a yard. Now write three more rules for `related(A, B)` at the end of the file and leave the first one alone:

1. A needs something that B offers.
2. A mentions a topic that is a kind of what B mentions.
3. A and B mention two different topics, and both are kinds of the same thing.

### Part B: predict, then ask (10 minutes)

Write down all answers to these four questions before you start Prolog:

- `related(beer_garden, Other).`
- `related(wine_bar, Other).`
- `related(bank, Other).`
- `related(heating, Other).`

### Part C: one more rule, and nothing else changes (10 minutes)

One of the answers will bother you: the beer garden is related to the bank, but not the bank to the beer garden. Add something to the end of the file that repairs this without changing a line above it.

### Part D: let an AI translate (15 minutes)

Give an AI the second of your three rules as Prolog, and the two tables `mentions(note, topic)` and `kind_of(topic, wider)`. Ask for one `SELECT` in SQL with the same result. Run it in SQLite. The judge is Prolog, not the AI.

<details>
<summary>Hints for the solution</summary>

**Part A.** The complete file is `rules.pl` in the folder of this chapter. The first rule:

```prolog {file=rules.pl}
% One note needs what the other offers.
related(A, B) :-
    needs(A, Thing),
    offers(B, Thing).
```

The second one goes from the topic to the wider one:

```prolog {file=rules.pl}
related(A, B) :-
    mentions(A, Topic),
    kind_of(Topic, Wider),
    mentions(B, Wider).
```

In the third, `First \= Second` stands behind the two conditions that fill the variables:

```prolog {file=rules.pl}
related(A, B) :-
    mentions(A, First),
    mentions(B, Second),
    First \= Second,
    kind_of(First, Wider),
    kind_of(Second, Wider).
```

**Part B.** The beer garden: only `bank`. The wine bar: `beer_garden` by the second rule, then `winter_terrace`, `terrace_boards` and `roof_cafe` by the third. The bank: `false`. The heating: the same three answers as before, because a new rule can add answers here but takes none away.

**Part C.** The obvious idea is `related(A, B) :- related(B, A).` It finds the beer garden, and then finds it again and again, for the rule can turn the pair around forever. A new name on top avoids this:

```prolog {file=rules.pl}
% It does not matter which of the two is named first.
together(A, B) :- related(A, B).
together(A, B) :- related(B, A).
```

`together(bank, Other).` now answers `beer_garden`. Pairs that worked in both directions before come twice.

**Part D.** One right solution:

```sql
SELECT a.note, b.note
FROM mentions AS a
JOIN kind_of AS k ON a.topic = k.topic
JOIN mentions AS b ON b.topic = k.wider;
```

You need the table `kind_of` with two rows and the two new rows in `mentions`. The result has four pairs: the three terrace notes and the wine bar, each with the beer garden.

</details>

### How to check your solution

- Each prediction was on paper before Prolog answered. Where you were wrong, you can name the fact or the rule that you overlooked.
- The three answers for `heating` are the same as before your new rules.
- Counter-check: change `offers(bank, cash).` to `offers(bank, advice).` and start again. `related(beer_garden, Other).` must now give `false.` If the bank is still there, your rule does not depend on what it offers.
- The SQL of the AI gives exactly the pairs of the second rule alone. To see those in Prolog, put `%` in front of the other rules.

## Summary

- Declarative programming describes the result. Other software finds the steps.
- An SQL query is a list of conditions for the rows you want. What you do not say, such as the order, is open.
- Logic programming consists of facts, rules and questions. Unification fits a question to them, and backtracking goes back to try the next possibility.
- The query planner chooses the way in SQL. Prolog has a fixed search. With an index or a `table`, you can change the way and keep the description.
- You give up the view of the cost, sometimes the certainty that it ends, and a clear difference between "no" and "not known".

Tilda still sends out slips of paper. They now have one more line at the bottom: "back by eleven". It says nothing about the shelves.

### Review questions

1. A query without `ORDER BY` has returned sorted rows for a year. May your program rely on it?
2. Why does `related(heating, Other)` give `hall_paint` twice?
3. What does Prolog answer to `mentions(X, terrace) = mentions(roof_cafe, Y).`?
4. A query was fast yesterday and takes minutes after a small change. Where do you look first?
5. Prolog answers `false`. Name three possible reasons.
6. What does a request to an AI have in common with an SQL query, and what is missing?

<details>
<summary>Answers</summary>

1. No. Without `ORDER BY`, the order is undefined, and a new version or a new index may change it.
2. There are two proofs, one through the cellar and one through the paint.
3. `X = roof_cafe, Y = terrace.` Both sides have a gap, and both can be filled.
4. At the plan, with `EXPLAIN QUERY PLAN`. A `SCAN` inside a `SCAN` compares every row with every other one.
5. It is not so, a fact is missing, or a name in the question is misspelled. A condition in the wrong place is a fourth one.
6. Both describe a result and leave out the way. The request has no fixed meaning for its words, and nobody tells you how the gaps were filled.

</details>

### New terms

declarative programming, query, logic programming, fact, rule, unification, query planner, backtracking. Short explanations are in the glossary (chapter @glossary).

### What comes next

Three languages gave the same seven pairs, and you compared them by eye. At seven, that works. But `moved.pl` looked reasonable and answered `false`, and you noticed only because you knew what should have come. The chapter "Testing: tests that prove something" writes such knowledge down, so that a program compares it every time and does not get tired.

## Sources {-}

1. SQLite, "SQLite Download Page", <https://www.sqlite.org/download.html>
2. SQLite documentation, "SELECT", section 4, "The ORDER BY clause", <https://www.sqlite.org/lang_select.html>
3. Philipp Körner, Michael Leuschel, João Barbosa and others: "Fifty Years of Prolog and Beyond", 2022, <https://arxiv.org/abs/2201.10816>
4. SWI-Prolog, "Download SWI-Prolog stable versions", <https://www.swi-prolog.org/download/stable>
5. SWI-Prolog manual, section 2.1, "Getting started quickly", <https://www.swi-prolog.org/man/quickstart.html>
6. SQLite documentation, "Query Planning", <https://www.sqlite.org/queryplanner.html>
7. SQLite documentation, "EXPLAIN QUERY PLAN", <https://www.sqlite.org/eqp.html>
8. OpenBSD manual pages, `pf.conf(5)`, <https://man.openbsd.org/pf.conf>
9. Robert Kowalski: "Algorithm = Logic + Control", Communications of the ACM 22(7), 1979, pages 424 to 436, <https://www.doc.ic.ac.uk/~rak/papers/algorithm%20=%20logic%20+%20control.pdf>
10. SWI-Prolog manual, section 7, "Tabled execution (SLG resolution)", <https://www.swi-prolog.org/pldoc/man?section=tabling>

Tilda, the helpers, the hardware store and all notes are invented.
