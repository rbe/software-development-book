# Databases: data that stays

**Learning goal:** After this chapter you can design a small data model, query it in SQL and explain what a transaction guarantees.

**Prerequisites:** chapters @data-structures, @query-language and @concurrency, and your state from chapter @networking. You need Go, `sqlite3` from chapter @declarative and, for two short comparisons, Python and Rust with Cargo.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with SQLite 3.46.1 (the command `sqlite3`), Go 1.26.8 with modernc.org/sqlite 1.64.0, Python 3.14.4 and Rust 1.93.1 with rusqlite 0.44.0. The queries of the loop with an ORM were counted with SQLAlchemy 2.1.10. The times come from one machine with four CPUs. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. A real power failure and the service under systemd were not tried out. PostgreSQL and MongoDB are described from their documentation or in general words. State: 31 December 2026.

## Why not simply a file?

Ludmila runs the office of a small music school. The school lends instruments, and a spreadsheet says who has what. A cello has been out for months, so Ludmila dials the number in its row. A bakery answers. The baker is friendly and has had this call before.

The Brandt family got a new number in spring. They have borrowed three instruments over the years, so their number stands in three rows. Two were corrected.

Nobody was careless here. The sheet asked for the same fact three times and had no way to notice that the answers differed. Files have more troubles of this kind:

| What you want | With files |
|---|---|
| each fact in one place | you copy it wherever you need it |
| two programs write at the same time | an entry gets lost, as in chapter @concurrency |
| several changes that belong together | each file is replaced safely, the group is not |
| a new question to the data | you write a new program |

A **relational database** takes over these jobs. It keeps data in tables, and other programs change and query them through one language, SQL. The idea comes from Edgar F. Codd of IBM. In 1970 he wrote that users must be "protected from having to know how the data is organized in the machine" [1]. Until then, a program followed the paths on which its data was stored, and broke when somebody rearranged them. Codd proposed to describe data only by its *relations*, which are tables without an order of the rows, and to leave the ways to the system.

The old way had good arguments too. Charles Bachman, who had built one of the first database systems, called the programmer a *navigator* who steers from record to record, in a Turing Award lecture of 1973 [2]. This is fast if you know the way. The two camps argued for years. The tables won, because questions come up that nobody has built a way for, and because computers became fast enough to look for the way themselves.

A program is quickly replaced, these days even in an afternoon. Its data stays, and so does a bad model of it. The AI that proposed the tables had never met your data and will not be there when they turn out wrong. You will, so judge them before they are full.

We use SQLite. It is a library that keeps a whole database in one file. Its makers say that it competes with `fopen`, the function that opens a file in C, and not with database servers [3]. A server such as PostgreSQL is the better choice if many programs on several computers write at the same time. The SQL in this chapter works there with small changes.

Both have a history that explains their character. Richard Hipp began SQLite in 2000 while working on software for a warship. Its data lay on a database server, and whenever that was down, the program showed an error and its makers got the blame. Hipp wondered why a server was needed at all, when the data could be read straight from the disk [4]. PostgreSQL goes back to a research project that Michael Stonebraker led in Berkeley from 1986, and it learned SQL only in 1994 [5].

A file is still right for a photo, a letter, or settings that you edit by hand. Your notes stay readable files too, as you will see.

## Tables and keys

Copy `school.sql` from the folder `databases` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into `aimee`. It describes what Ludmila needs. A family is one table:

```sql {file=school.sql}
CREATE TABLE families (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    phone TEXT NOT NULL
);
```

Each column has a name and a type. `NOT NULL` forbids an empty value. The **primary key** is the column that identifies a row: every value occurs once. The name would be a bad one, because two families can be called Brandt, and people change their names. So each row gets a number that means nothing and never changes.

`instruments` looks alike, with `id`, `kind` and `size`. The third table connects the two:

```sql {file=school.sql}
CREATE TABLE loans (
    id            INTEGER PRIMARY KEY,
    instrument_id INTEGER NOT NULL REFERENCES instruments (id),
    family_id     INTEGER NOT NULL REFERENCES families (id),
    since         TEXT NOT NULL,
    returned      TEXT -- NULL: still at home with the family
);

-- An instrument can be in one place only.
CREATE UNIQUE INDEX one_place ON loans (instrument_id) WHERE returned IS NULL;
```

`family_id` is a **foreign key**: its value must be a primary key in another table. A loan does not copy the family, it points to it. The description of all tables, columns, keys and rules together is the **schema**.

Create the database, open it, and try to lend a violin to a family that does not exist. The file already holds three families, four instruments and four loans:

```console {os=all}
$ sqlite3 school.db ".read school.sql"
$ sqlite3 school.db
```

```sql
PRAGMA foreign_keys = ON;
INSERT INTO loans (instrument_id, family_id, since) VALUES (2, 9, '2026-10-05');
```

```text
Runtime error: FOREIGN KEY constraint failed (19)
```

Lending the cello to a second family fails as well, with `UNIQUE constraint failed`. That is the last seat from chapter @concurrency: two clicks at the same time cannot book the same cello, because question and booking are one step inside the database. Such a rule holds for every program that will ever use the file, the careless ones included.

> **Careful:** SQLite checks foreign keys only if you ask for it with `PRAGMA foreign_keys = ON`, in every new connection, so that old databases keep working [6]. Without that line, family 9 gets a violin. SQLite is also relaxed about types and stores the text `last Tuesday` in a column for numbers unless the table is marked `STRICT` [6].

## SQL: ask and change

`SELECT` describes a result, as in chapter @declarative. You leave the steps to the database. New are groups and counting:

```sql
SELECT kind, count(*) FROM instruments GROUP BY kind ORDER BY kind;
```

```text
cello|1
clarinet|1
violin|2
```

`GROUP BY` makes one row out of all rows with the same kind, and `count(*)` says how many there were.

Three commands change data. `INSERT` you have seen. The other two take a condition:

```sql
UPDATE families SET phone = '555 0190' WHERE name = 'Brandt';
DELETE FROM loans WHERE returned < '2026-01-01';
```

One row is changed, and the next call about the cello reaches the Brandts. The `DELETE` finds nothing here. Without `WHERE`, both commands apply to *every* row, and nobody asks whether you are sure. Write the condition as a `SELECT` first, look at the rows, and then turn it into a `DELETE`.

### NULL is not a value

Which instruments are still out? Predict the answers of both queries:

```sql
SELECT id FROM loans WHERE returned = NULL;
SELECT id FROM loans WHERE returned IS NULL;
```

The first one finds nothing, the second one finds loans 2 and 3. `NULL` means "unknown". Is an unknown date equal to an unknown date? Unknown. So a comparison with `NULL` is neither true nor false but `NULL` again, and `WHERE` keeps only rows for which the condition is true. Remember this, because Aimee will stumble over it.

## Joins: put tables together

Ludmila wants a list with instrument, name and phone number. These are in three tables. A **join** combines rows of two tables that belong together:

```sql
SELECT instruments.kind, families.name, families.phone
FROM loans
JOIN instruments ON instruments.id = loans.instrument_id
JOIN families ON families.id = loans.family_id
WHERE loans.returned IS NULL
ORDER BY instruments.kind;
```

```text
cello|Brandt|555 0190
violin|Okafor|555 0117
```

Read each `JOIN` as "and beside it the row for which this is true". The keys that you separated a moment ago are put together again, for this one question.

What is free to lend? A normal join drops every instrument without a loan, and those are the ones we want. `LEFT JOIN` keeps all rows of the table on the left and fills the gaps with `NULL`:

```sql
SELECT kind, size
FROM instruments
LEFT JOIN loans ON loans.instrument_id = instruments.id AND loans.returned IS NULL
WHERE loans.id IS NULL
ORDER BY instruments.id;
```

```text
violin|1/2
clarinet|full
```

If you forget `ON`, SQLite joins every row with every other: 4 loans and 3 families make 12 rows. A result that is far too long usually has this cause.

## Normalization: every fact once

Here is Ludmila's old sheet, shortened:

| Instrument | Size | Family | Phone | Since |
|---|---|---|---|---|
| violin | 1/4 | Brandt | 555 0142 | 2025-09-08 |
| cello | 1/2 | Brandt | 555 0190 | 2026-02-02 |
| violin | 1/4 | Okafor | 555 0117 | 2026-09-14 |

It has three faults, and they have one cause. Change the phone number, and you must find every copy. Delete the last loan of a family, and its number is gone too. Buy a flute, and there is no place for it until somebody borrows it. The sheet describes families, instruments and loans in the same row.

**Normalization** means splitting tables until each fact stands in one place. Codd's paper already has the word, for its first step: no lists inside a cell [1]. A cell with `violin, cello` is a table that wants to get out. For the rest, one question goes a long way: *what does this column describe?* The phone number describes the family, so it belongs where `families.id` is the key.

Sometimes a copy is intended. An invoice keeps the address to which it was sent, even if the customer moves. That is another fact, "the address on that day", and it only looks the same.

### The data model of Aimee

Now the notes. `aimeed` holds them in memory and reads every file again at each start. From now on they live in a database, in two tables:

![Two tables. words has word, document_id and count. documents has id, name, title, text, date and origin. An arrow leads from document_id in words to id in documents, from many to one.](../images/data-model.svg)
*Figure: The inverted index has become a table. One document has many words, and each row of `words` points to one document.*

A document has many words, and a word is in many documents. Such a relation, many to many, always needs a table of its own, like `loans` before. `words` is the inverted index from chapter @data-structures, with one row for each pair:

```go {file=store/schema.go}
	CREATE TABLE words (
		word        TEXT NOT NULL,
		document_id INTEGER NOT NULL REFERENCES documents (id) ON DELETE CASCADE,
		count       INTEGER NOT NULL,
		PRIMARY KEY (word, document_id)
	);
```

This key has two columns: the pair occurs once. `ON DELETE CASCADE` says that the words of a document go when the document goes. The date may be `NULL`, because not every document has one.

`words` contains nothing that is not in the text already. By the rule, it should not exist. It is a copy for speed, and the price is that both must always change together. We pay it in [the section after next](#transactions-acid-all-or-nothing).

### Your turn: a query becomes SQL (20 minutes)

Before you copy our version, write a piece of it yourself. A search arrives as a tree from chapter @query-language, and the database wants a condition. Copy `query/sql_test.go` from the folder `databases` of the repository into your folder `query`, and write `query/sql.go` with one function:

```go
func ToSQL(node Node) (string, []any)
```

It returns the text of the condition and the list of the values that belong into it:

| Node | Condition | Values |
|---|---|---|
| `Word` | `id IN (SELECT document_id FROM words WHERE word = ?)` | the word |
| `Since` | `(date IS NOT NULL AND date >= ?)` | the date |
| `Before` | `(date IS NOT NULL AND date < ?)` | the date |
| `Not` | `NOT ` and the condition of the node inside | those of the node inside |
| `And` | `(`, left condition, ` AND `, right condition, `)` | first the left ones, then the right ones |
| `Or` | the same with ` OR ` | the same |

Each `?` is a place for a value, which travels beside the command. [The section on SQL injection](#sql-injection-never-paste-values-into-a-command) says why, and what `IS NOT NULL` is good for, you will see [after that](#from-your-query-language-to-sql). Go through the tree with a `switch` over the type, as `Match` does. You are done when this is green:

```console {os=all}
$ go test ./query -run ToSQL
```

### Copy the rest

Commit your own work, so that you can always return to it. The two new files have to be added by name, or `git commit -a` leaves them out. Then make a branch, and delete the folder `folder`, whose work `store` takes over:

```console {os=all}
$ git add query/sql.go query/sql_test.go
$ git commit -a -m "Conditions in SQL"
$ git switch -c databases
$ git rm -r folder
```

Now copy from the folder `databases` of the repository: the folders `store`, `trials`, `cmd`, `api` and `deploy`, and the files `go.mod`, `go.sum`, `Makefile`, `README.md` and `.gitignore`. Leave out `query`: apart from the two files that you have already, nothing there is new. Put your target `check` back into the `Makefile`. `git diff --stat` lists the old files that differ. New files are not in that list, `git status` names them.

**What changed.** Read these files first, in this order:

| File | What it does |
|---|---|
| `store/schema.go` | the tables, and the steps that change them (61 lines, new) |
| `store/store.go` | opens the database, stores and deletes documents (142 lines, new) |
| `store/search.go` | asks the database and calculates the scores (108 lines, new) |
| `cmd/aimeed/main.go` | fills the database at the start, in place of the index in memory |

The new lines in `go.mod` name the first foreign library of the service, `modernc.org/sqlite`. It is SQLite translated into Go, so you need no C compiler.

```console {os="Linux, macOS"}
$ make bin/aimeed
$ AIMEE_NOTES=collection bin/aimeed
Watching collection: 40 notes
Stored in aimee.db: 40 notes, after 11 ms
Listening on http://127.0.0.1:8080
```

**Windows:** Build with `go build -o bin/ ./cmd/aimeed`, and set `AIMEE_NOTES` as in chapter @operating-system.

`python3 clients/ask.py terrace` in a second terminal answers as before. The setting `AIMEE_DB` names another file for the database. Under systemd, `deploy/aimeed.service` puts it into `/var/lib/aimee`, so the service no longer needs the right to write into the folder of notes. Stop the service with Ctrl and C, and look at the data without it:

```console {os=all}
$ sqlite3 aimee.db "SELECT word, count FROM words WHERE document_id = 1 ORDER BY count DESC, word LIMIT 3"
```

## Indexes: find rows quickly

You know the difference between walking through a list and looking something up. A database has the same choice. A **database index** is an extra, sorted structure that leads from the values of a column to the rows. SQLite keeps it as a tree on the disk and finds an entry by halving, like the binary search in chapter @algorithms [7].

Every primary key and every `UNIQUE` column has an index already. The schema of Aimee adds one more, because `words` is sorted by word first and by document second. That order is useless for the question "which words does document 1000 have?", and SQLite asks it for every document you delete or replace:

```go {file=store/schema.go}
	CREATE INDEX words_by_document ON words (document_id);`,
```

To see the effect, you need more notes. Make the big folder as in chapter @faster, and load it into a database of its own. Stop the service when it is listening:

```console {os="Linux, macOS"}
$ python3 big.py big 2000
$ AIMEE_NOTES=big AIMEE_DB=big.db bin/aimeed
$ sqlite3 big.db
```

`EXPLAIN QUERY PLAN` shows the plan, and `.timer on` the time. Ask, drop the index, and ask again:

```sql
.timer on
EXPLAIN QUERY PLAN SELECT count(*) FROM words WHERE document_id = 1000;
SELECT count(*) FROM words WHERE document_id = 1000;
DROP INDEX words_by_document;
```

| | Plan | Time |
|---|---|---|
| with the index | `SEARCH words USING ... INDEX words_by_document` | below 0.1 ms |
| without | `SCAN words USING ... sqlite_autoindex_words_1` | 10 to 20 ms |

`SCAN` reads all 340,000 rows. The answer is the same in both cases, for us 174. If you replace 2,000 documents, it is read 2,000 times.

Then why not an index on every column? Each one takes space, here 5 of 21 megabytes, and must be updated with every change. Make one when a query you really use shows a `SCAN` over a large table. Put it back now:

```sql
CREATE INDEX words_by_document ON words (document_id);
```

## Transactions (ACID): all or nothing

A child of the Okafor family has outgrown the quarter-size violin and swaps it for the next size. That is two changes: the old loan ends, a new one begins. If the computer stops between them, the small violin is back on paper, the bigger one is in nobody's name, and it is at the Okafors' home.

A **transaction** is a group of changes that takes effect as a whole or not at all. In SQL it stands between `BEGIN` and `COMMIT`. `ROLLBACK` takes everything back:

```sql
BEGIN;
DELETE FROM loans;
SELECT count(*) FROM loans;
ROLLBACK;
SELECT count(*) FROM loans;
```

The answers are 0 and 4. Inside, you see your own changes. After the `ROLLBACK`, nothing has happened.

The idea is older than the computer. In 1981, Jim Gray derived it from contracts and explained it with a wedding: both are asked, both say yes, and only then does it hold, for both and at the same moment. If one of them says no, nobody is half married [8].

What a transaction promises has four parts. In 1983, Theo Härder and Andreas Reuter gave them the short name **ACID** [9]:

| Letter | Promise | At the music school |
|---|---|---|
| **A**tomicity | all changes or none | no return without the new loan |
| **C**onsistency | the rules of the schema hold at the end | no loan to a family that does not exist |
| **I**solation | others do not see it half done | a list printed in the middle shows the old state |
| **D**urability | what is confirmed stays, even if the power fails | after "saved", you may go home |

Three of them have a catch. Consistency covers only the rules that you wrote into the schema. If you book the wrong family, the database agrees politely. Durability needs a disk that really writes when it is told to, as with `fsync` in chapter @files-and-errors. And isolation has degrees.

### Two at the same time: isolation

The school also sells violin strings, and ten are left. Ludmila sells three. At the same moment, Pavel in the next room sells two. Both programs read the number, subtract, and write the result. `trials/lost.py` does it with two connections:

```python {file=trials/lost.py}
def careless(ludmila, pavel):
    one = ludmila.execute("SELECT number FROM stock").fetchone()[0]
    two = pavel.execute("SELECT number FROM stock").fetchone()[0]
    ludmila.execute("UPDATE stock SET number = ?", (one - 3,))
    pavel.execute("UPDATE stock SET number = ?", (two - 2,))
```

`transaction` does the same between `BEGIN` and `COMMIT`. `onestep` does not read at all and says `SET number = number - ?`. Five strings should be left. Predict all three:

```console {os=all}
$ python3 trials/lost.py careless
Strings left: 8
$ python3 trials/lost.py transaction
Refused: database is locked
Strings left: 7
$ python3 trials/lost.py onestep
Strings left: 5
```

The first run loses an update: Pavel's 8 replaces Ludmila's 7. It is the race from chapter @concurrency, with a table in place of a variable. In the second, SQLite notices that Pavel has read a number that is no longer true. It refuses to write, with a message that could be clearer, and Pavel's program has to start again at its `BEGIN`. In the third, the database subtracts, and nothing can come in between.

The **isolation level** says how much a transaction may notice of others that run at the same time. With *read committed*, every single command sees only confirmed data, but between two commands others may have changed it. This is what PostgreSQL does unless you ask for more [10], and it would not have refused Pavel. *Serializable* promises a result as if the transactions had run one after another. Its price is that a transaction can be refused and must be repeated. SQLite knows only this strict level, and gets it by letting one connection write at a time [11]. Aimee asks for that right at the beginning of a transaction (`_txlock` in `Open`), so it waits at the door and is not refused halfway.

### A document and its words

Document and words must change together. `write` in `store/store.go` does that. The words are counted before the transaction begins, so that nobody waits for it:

```go {file=store/store.go}
	tx, err := s.db.Begin()
	if err != nil {
		return err
	}
	defer tx.Rollback() // does nothing after a Commit
```

Everything after that goes through `tx`. The `defer` takes care of every early `return err`. Then the document is written, and its old words are deleted:

```go {file=store/store.go}
	if _, err := tx.Exec("DELETE FROM words WHERE document_id = ?", id); err != nil {
		return err
	}
	insert, err := tx.Prepare("INSERT INTO words (word, document_id, count) VALUES (?, ?, ?)")
	if err != nil {
		return err
	}
	defer insert.Close()
	for word, count := range counts {
		if _, err := insert.Exec(word, id, count); err != nil {
			return err
		}
	}
	return tx.Commit()
```

Only the last line makes it real. A search that runs at the same moment sees the old version, with all its words. The lock of the package `index` is no longer needed. In the mode that `Open` switches on, called WAL for "write-ahead log", readers and a writer do not wait for each other, but there is only one writer at a time [12]. The others wait up to five seconds for their turn.

## SQL injection: never paste values into a command

The program `trials/careless.go` looks for a note by its title. It is **faulty on purpose**:

```go {file=trials/careless.go}
	command := "SELECT name FROM documents WHERE title = '" + os.Args[2] + "'"
```

It prints the command and then runs it. Make a copy of the database first, with the service stopped, and predict the last two:

```console {os="Linux, macOS"}
$ cp aimee.db copy.db
$ go run trials/careless.go copy.db "Terrace boards"
SELECT name FROM documents WHERE title = 'Terrace boards'
Found: 1
$ go run trials/careless.go copy.db "Jana's birthday"
SELECT name FROM documents WHERE title = 'Jana's birthday'
SQL logic error: near "s": syntax error (1)
exit status 1
$ go run trials/careless.go copy.db "x' OR '1'='1"
SELECT name FROM documents WHERE title = 'x' OR '1'='1'
Found: 40
```

An honest apostrophe breaks the program, and that is the warning. The third input closes the quotes and adds a condition that is always true, so every note is found. With several users, these would be the notes of the others too. It gets worse:

```console {os="Linux, macOS"}
$ go run trials/careless.go copy.db "x'; UPDATE documents SET text = ''; --"
SELECT name FROM documents WHERE title = 'x'; UPDATE documents SET text = ''; --'
Found: 0
$ sqlite3 copy.db "SELECT count(*) FROM documents WHERE text = ''"
40
```

The program only wanted to search, and all forty texts are gone. This is **SQL injection**: input that was meant as a value is read as a part of the command.

Do not try to filter apostrophes. Jana's birthday needs one. The cure is to send command and value separately. In a **prepared statement**, the database first reads the command, with a placeholder `?` for each value. After that its meaning is fixed, and whatever arrives for the `?` is only a value. In Go, you hand the values over as further arguments, and the library does the rest [13]:

```go {file=store/store.go}
	_, err := s.db.Exec("DELETE FROM documents WHERE name = ?", name)
```

The same idea in Python, here with a join that finds the notes with one word:

```python {file=trials/careful.py}
rows = connection.execute(
    "SELECT name, count FROM words JOIN documents ON id = document_id WHERE word = ? ORDER BY name",
    (word,),
)
```

And in Rust, with the library `rusqlite`:

```rust {file=trials/careful.rs}
    let mut statement = connection.prepare(
        "SELECT name, count FROM words JOIN documents ON id = document_id WHERE word = ?1 ORDER BY name",
    )?;
    let mut rows = statement.query([word])?;
```

All three languages use the same SQL, because the work is done in the database:

```console {os=all}
$ python3 trials/careful.py aimee.db terrace
2026-01-25-winter-terrace.txt 2
2026-05-23-terrace-boards.txt 2
2026-06-11-roof-cafe.txt 1
$ cargo run -q --manifest-path trials/Cargo.toml -- aimee.db terrace
```

The program in Rust prints the same three lines. With `"x' OR '1'='1"` as the word, both print nothing, because no note has such a word.

A placeholder stands for a value and never for the name of a table or a column. If a user may choose the column to sort by, compare the choice with a list of allowed names. The chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book follows the same fault through command lines and web pages.

> **Remember:** If you see SQL joined with `+` or a format string, ask where each piece comes from. This is the first thing to look for in a generated program.

## From your query language to SQL

Aimee's search has a language of its own, and `query.Parse` turns it into a tree. You have written the function that makes a condition in SQL out of the tree. This is ours, to compare:

```go {file=query/sql.go}
func ToSQL(node Node) (string, []any) {
	switch n := node.(type) {
	case Word:
		return "id IN (SELECT document_id FROM words WHERE word = ?)", []any{n.Text}
	case Since:
		return "(date IS NOT NULL AND date >= ?)", []any{n.Date}
	case Before:
		return "(date IS NOT NULL AND date < ?)", []any{n.Date}
	case Not:
		inner, values := ToSQL(n.Inner)
		return "NOT " + inner, values
	case And:
		return both(n.Left, "AND", n.Right)
```

`Or` follows in the same way. `both`, a small function of its own, translates the two sides, joins the texts and joins the lists of values in the same order. It is the walk that `Match` takes, only that this one ends in a sentence and not in an answer. For `terrace not since:2026-05`, the result is:

```text
(id IN (SELECT document_id FROM words WHERE word = ?)
 AND NOT (date IS NOT NULL AND date >= ?))
values: "terrace", "2026-05"
```

There is a `+` between pieces of SQL here, right after the warning. Every piece comes from our own program, and what the user typed is in `values`. So a query of any shape can be translated, and none of its words becomes a command.

### The trap with the unknown date

Why `date IS NOT NULL AND`? With an unknown date, `date >= '2026-05'` is `NULL`, and the document is not found. That looks right. But `NOT NULL` is `NULL` again, so `not since:2026-05` would not find it either. `Match` says it should: a document without a date is not since May. With `IS NOT NULL` in front, the bracket is plainly false, and its opposite is true.

You do not see such a mistake in the collection, since all forty notes have a date. We found it with a twin. The package `index` answers the same queries in memory, in another way. A test builds a thousand random trees and compares:

```go {file=store/store_test.go}
	for range 1000 {
		node := randomQuery(4)
		hits, err := s.Search(node)
		if err != nil {
			t.Fatal(err)
		}
		if !agree(hits, twin.Rank(node)) {
```

`agree` compares the names, their order and the scores. Take `date IS NOT NULL AND` out of the case `Since` and run `go test ./store`. Within a few trees the test shows a query on which the two disagree. Put them back. So the package `index` stays, although the service no longer uses it.

`Search` in `store/search.go` puts the condition behind `SELECT id, name, title, text FROM documents WHERE`, and Go calculates the scores from the counts in `words`, with the formula from chapter @algorithms.

### When a library writes the SQL

`ToSQL` spares the users of Aimee some SQL. An **object-relational mapper**, ORM for short, spares it the programmer: every table becomes a class, every row an object, and a foreign key a list of objects. With SQLAlchemy, a library for Python, Ludmila's families and the number of their loans look like this:

```python
for family in session.scalars(select(Family)):
    print(family.name, len(family.loans))
```

No values are pasted, and there is less to type. The price is in the second line. How many queries do three families cost? We counted four: one for the families, and another one for each family, because the library fetches `family.loans` only when the loop touches it [14]. A list of N things costs N+1 queries, and that is called the **N+1 problem**.

You can build it without a library too. `trials/queries.py` lists all documents with the number of their words, first with a query for each document and then with one join. It counts with `set_trace_callback`, which hands over every command that SQLite gets:

```console {os=all}
$ python3 trials/queries.py big.db
one_by_one, queries: 2001, 38 ms
at_once, queries: 1, 39 ms
same list: True
```

The times are equal, and that is the trap. For SQLite, a query is a function call [15]. A database server is asked over the network, and if one way there and back takes half a millisecond, 2,001 of them take a second. The page that was quick on your computer is slow for everybody else. `EXPLAIN QUERY PLAN` does not warn you either, since each of the small queries uses its index. So count the queries. The cure is one query with a join, or a word to the library that it should fetch the loans along with the families. With `selectinload(Family.loans)`, SQLAlchemy needed two.

## Migrations: change the schema later

Until now, a note that came with `POST /notes` was written as a file. Now it goes straight into the database. That creates a problem. When `aimeed` starts, it deletes the documents whose file has disappeared, and such a note never had a file. The database must know where a document came from, so `documents` needs another column.

In a new database you would just add it to `CREATE TABLE`. But there are databases with real notes in them. A **migration** is a step that brings an existing schema, with all its data, from one version to the next. Aimee keeps its steps in a list:

```go {file=store/schema.go}
	`ALTER TABLE documents ADD COLUMN origin TEXT NOT NULL DEFAULT 'folder';`,
```

This is the second step. Each existing row gets `folder`, and that is true, because there was no other way in. The first step is the `CREATE TABLE` that you know. The database remembers in `user_version`, a number that SQLite keeps for the application, how many steps it has had. `Open` runs the rest, each in a transaction together with the new number:

```go {file=store/schema.go}
	for i, step := range migrations[version:] {
		if err := apply(db, step, version+i+1); err != nil {
			return fmt.Errorf("migration %d: %w", version+i+1, err)
		}
	}
```

A step that has been delivered is never changed again, since somewhere it has already run. A mistake is corrected by a further step.

A generated migration needs an especially careful look. Suppose an assistant proposes `ALTER TABLE documents ADD COLUMN owner TEXT NOT NULL;`. On an empty table this works, and a test with a new database is green. On a table with rows, SQLite refuses: `Cannot add a NOT NULL column with default value NULL`. That is the friendly case. `DROP COLUMN` succeeds and takes the data with it. So test a migration on a database of the old version *with data in it*, as `TestMigrationsKeepTheData` does.

### Copy first

Before a migration, make a copy. Start the service with a new database, `AIMEE_DB=fresh.db`, and leave it running. Then copy the file in a second terminal. This way is **wrong**:

```console {os="Linux, macOS"}
$ cp fresh.db wrong.db
$ sqlite3 wrong.db "SELECT count(*) FROM documents"
Error: in prepare, no such table: documents
```

The new data was still in `fresh.db-wal`, a second file that belongs to the database while it is in use. The copy lacks it, and nobody would have noticed before the day it was needed. SQLite makes a correct copy itself, even while others write [16]:

```console {os=all}
$ sqlite3 fresh.db ".backup good.db"
$ sqlite3 good.db "SELECT count(*) FROM documents"
40
```

The second command is part of it. A backup that was never opened is a hope. To restore, stop the service and start it with the copy: `AIMEE_DB=good.db`. The chapter ["Backups That Nobody Can Delete"](https://github.com/rbe/security-book/blob/main/chapters/server-backup/content/server-backup.md) of the Security Book goes on from here: the database writes a copy first, and the backup takes that along.

This matters more than before. Your files can fill the database again at any time, but a note that came over the network is only there. `python3 aimee.py` does not see it either, because it still reads the folder.

## NoSQL: when a table does not fit

Under the name **NoSQL database**, people collect databases that do without the relational model. The name became popular through a meeting in San Francisco in 2009 and says little about what they have in common [17]. There are four usual kinds:

| Kind | Stores | Fits |
|---|---|---|
| key-value | one value for each key, like a map | sessions, caches |
| document | whole records with inner lists, often like JSON | records that are always read as a whole |
| wide-column | rows with changing columns, spread over many machines | very many measurements and events |
| graph | nodes and edges | networks, "friends of friends" |

The documentation of MongoDB, a document database, gives the opposite advice to normalization: "data that's accessed together should be stored together" [18]. A loan would then carry the family inside it. One read brings everything, without a join. The phone number is in several places again, and keeping them equal is the job of your program. The database does not force a schema on you either. There is still one, but it is now spread over all the programs that read the data.

So ask what you want to do. If you do not know yet which questions will come, tables are the safe start, because any column can be joined and searched later. Data in the shape of JSON is no reason to leave: SQLite and PostgreSQL both store it in a column. Choose another kind when you can name the query or the amount of data that tables cannot handle.

## Exercise: pull the plug, then attack

### Part A: break off in the middle (25 minutes)

`trials/halfway.go` swaps the violin of the Okafors in `school.db`. If the variable `BREAK` is set, it ends abruptly between the two changes. With the word `together`, both are in one transaction. Make a fresh `school.db`, then write down for each of the two what the Okafors have afterwards:

```console {os="Linux, macOS"}
$ mv school.db old.db
$ sqlite3 school.db ".read school.sql"
$ BREAK=yes go run trials/halfway.go together
$ sqlite3 school.db "SELECT * FROM loans WHERE family_id = 2"
$ BREAK=yes go run trials/halfway.go
$ sqlite3 school.db "SELECT * FROM loans WHERE family_id = 2"
```

**Windows:** In PowerShell, set the variable first with `$env:BREAK = "yes"`.

Then do it to Aimee. Copy five notes of the collection into a new folder `five` and start `aimeed` with it and with `AIMEE_DB=five.db`. Stop it. Put `os.Exit(1)` in front of the line with `tx.Prepare` in `store/store.go`, and `"os"` into the imports. Change a word in one of the five notes, build, and start again. What do `documents` and `words` say about this note? You can delete `five` afterwards.

### Part B: an injection that must fail (15 minutes)

Remove the `os.Exit(1)`. Send the attacks on `careless.go` to the running service, and invent one of your own:

```console {os="Linux, macOS"}
$ curl -G --data-urlencode "q=x' OR '1'='1" http://127.0.0.1:8080/search
```

Why can `ToSQL` not be fooled, although it builds its SQL from pieces?

### Part C: a migration on trial (15 minutes)

Add the line with `owner` from [the last section](#migrations-change-the-schema-later) as a third step in `store/schema.go`. Which message does `TestMigrationsKeepTheData` give? Repair the step so that all tests pass. Then remove it again and do not start the service in between, since a database never goes back to version 2.

### Part D: on your own (45 minutes)

Design the data model for something you own: books, tools, records, recipes. At least three tables, one of them for a many-to-many relation, with keys, `NOT NULL` and one rule that forbids nonsense. Draw it like the figure. Fill in ten rows and answer three questions, one of them with a `LEFT JOIN`. There is no solution here.

<details>
<summary>Hints for the solution</summary>

**Part A.** With `together`, violin 1 is still with the Okafors, as if nothing had happened. Without it, the violin is returned and the new loan is missing: `3|1|2|2026-09-14|2026-10-05`. In Aimee, `documents` has the old text, and all the old words are there, although the program had already replaced the one and deleted the others. After the next start without `os.Exit(1)`, the new word is found.

**Part B.** The answer is `"hits":[]`. The query language reads the input as two strange words with an `or` between them, and each word goes to the database as a value. The pieces of SQL are constants in our program. The input decides only which pieces are used and how often.

**Part C.** `migration 3: ... Cannot add a NOT NULL column with default value NULL`. The other tests complain too, because `store.go` stores documents without an owner. `NOT NULL DEFAULT 'me'` makes them pass. Whether `'me'` is *true* for every old row is a question that no test answers.

**Part D.** If you copy the same text into two rows, ask what it describes. If you want to write a list into a cell, you have found another table.

</details>

### How to check your solution

- Part A: the counter-check is the run without `together`. If it also leaves the violin with the Okafors, `BREAK` was not set.
- Part B: the same input must find all notes with `careless.go` and none here. `sqlite3 aimee.db "SELECT count(*) FROM documents WHERE text = ''"` says 0.
- Part C: `go test ./store` is green, and `git diff` shows no change in the end.
- Part D: try to break your own rules. Insert a row that points to nothing, and the same pair twice. Both must be refused, with `PRAGMA foreign_keys = ON`.

## Summary

- A relational database keeps facts in tables. A primary key identifies a row, a foreign key points to one, and a join puts the rows together again.
- Every fact stands in one place. A copy for speed is allowed if something makes sure that both change together.
- `NULL` means unknown. A comparison with it is never true, and neither is its opposite.
- An index makes a search fast and every change a little slower. `EXPLAIN QUERY PLAN` shows whether it is used.
- A transaction takes effect as a whole or not at all, stays within the rules of the schema, is not seen half done, and lasts once it is confirmed.
- Whoever reads, calculates and writes back can lose somebody else's change. Let the database calculate, or be ready to repeat a refused transaction.
- An ORM writes the SQL for you. Count the queries that it sends.
- Values travel through placeholders and are never pasted into a command.
- A schema changes in small numbered steps, tested on old data, after a copy that somebody has opened.

Ludmila now changes a phone number once. The baker has asked whether he should still expect her calls.

### Review questions

1. Why is the name of a family a bad primary key?
2. A list shows all instruments with the family that has them now. The clarinet is missing. Which word in the query do you change?
3. An assistant proposes a column `phone` in `loans`, "to save a join". What do you answer?
4. Which of the four letters of ACID helps when two people book the last cello at the same moment, and what else is needed?
5. Your query on a table with 300,000 rows is slow, and the plan says `SCAN`. What do you do, and what does it cost?
6. A page with 50 orders takes three seconds on the server and is quick on your computer. Every plan shows an index. What do you count?

<details>
<summary>Answers</summary>

1. Two families can have the same name, and names change. Every loan that points to the name would have to change with it.
2. `JOIN` becomes `LEFT JOIN`. If there is a condition on the loans, it belongs into `ON`.
3. The number describes the family. In `loans` it would be a copy that goes out of date, as in the old sheet. A join over a primary key is cheap.
4. Isolation: neither sees a half-done booking. But the rule "one place only" has to be in the schema, here as a `UNIQUE` index. Then the second booking is refused, and consistency holds.
5. Make an index on the column in the condition and look at the plan again. It costs space and some time for each change.
6. The queries. Probably there is one for the list and one for each order, and each makes a trip to the database server. A join or a second query for all 50 orders replaces them.

</details>

### New terms

relational database, primary key, foreign key, schema, join, normalization, database index, transaction, ACID, isolation level, SQL injection, prepared statement, object-relational mapper, N+1 problem, migration, NoSQL database. Short explanations are in the glossary (chapter @glossary).

### What comes next

The notes now survive a restart, and other programs can ask for them in JSON. What Aimee lacks is a face. Nobody in your family will type `curl` to find out when the bins are collected. In chapter @web-application, Aimee gets a page with a search field.

## Sources {-}

1. E. F. Codd: "A Relational Model of Data for Large Shared Data Banks", Communications of the ACM, volume 13, number 6, June 1970, <https://web.eecs.umich.edu/~michjc/eecs584/Papers/codd_1970.pdf>
2. Charles W. Bachman: "The Programmer as Navigator", Turing Award lecture 1973, Communications of the ACM, November 1973, <https://www.arabou.edu.kw/faculties/computer/Documents/ReadingList/ITC/a1973-bachman.pdf>
3. SQLite, "Appropriate Uses For SQLite", <https://www.sqlite.org/whentouse.html>
4. CoRecursive, episode 66: "The Untold Story of SQLite", an interview with Richard Hipp, 2021, <https://corecursive.com/066-SQLite-with-richard-hipp/>
5. PostgreSQL documentation, "A Brief History of PostgreSQL", <https://www.postgresql.org/docs/current/history.html>
6. SQLite, "Quirks, Caveats, and Gotchas In SQLite", <https://www.sqlite.org/quirks.html>
7. SQLite, "Query Planning", <https://www.sqlite.org/queryplanner.html>
8. Jim Gray: "The Transaction Concept: Virtues and Limitations", 1981, <https://www.cs.purdue.edu/homes/bb/cs542-06Spr-bb/TCVL-Gray-81.pdf>
9. Theo Haerder and Andreas Reuter: "Principles of Transaction-Oriented Database Recovery", ACM Computing Surveys, volume 15, number 4, December 1983, <https://cs-people.bu.edu/mathan/reading-groups/papers-classics/recovery.pdf>
10. PostgreSQL documentation, "Transaction Isolation", <https://www.postgresql.org/docs/current/transaction-iso.html>
11. SQLite, "Isolation In SQLite", <https://sqlite.org/isolation.html>
12. SQLite, "Write-Ahead Logging", <https://www.sqlite.org/wal.html>
13. Go documentation, "Avoiding SQL injection risk", <https://go.dev/doc/database/sql-injection>
14. SQLAlchemy 2.1 documentation, "Relationship Loading Techniques", <https://docs.sqlalchemy.org/en/21/orm/queryguide/relationships.html>
15. SQLite, "Many Small Queries Are Efficient In SQLite", <https://www.sqlite.org/np1queryprob.html>
16. SQLite, "How To Corrupt An SQLite Database File", section "Backup or restore while a transaction is active", <https://www.sqlite.org/howtocorrupt.html>
17. Martin Fowler: "NosqlDefinition", <https://www.martinfowler.com/bliki/NosqlDefinition.html>
18. MongoDB Manual 8.0, "Data Modeling", <https://mongodb.com/docs/v8.0/data-modeling>

Ludmila, Pavel, the music school, its families, the bakery and the reports in `big` are invented.
