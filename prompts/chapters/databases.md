# Databases: data that stays

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can design a small data model, query it in SQL and explain what a transaction guarantees.
- **Prerequisites:** chapters @data-structures, @query-language and @concurrency, and your state from chapter @networking. You need Go, `sqlite3` from chapter @declarative and, for two short comparisons, Python and Rust with Cargo.
- **Why it matters:** Alone: data outlives every program, and so does a bad model. With AI: it proposes tables and migrations without having met the data.
- **Languages:** Go leads, together with SQL. The same query with a placeholder in Python and Rust.
- **Aimee:** before: `aimeed` holds the index in memory, and `POST /notes` writes a file. After: package `store` with SQLite implements `api.Notes`, `query.ToSQL` translates the tree, a note over HTTP is only in the database. Setting `AIMEE_DB`. The package `folder` is gone, `index` stays as a twin for the tests.
- **People:** Charles Bachman, Jim Gray, Michael Stonebraker, Richard Hipp.
- **Security Book:** `untrusted-input`: SQL injection, in the section on injection. `server-backup`: let the database write a copy first, in the section on migrations.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. A real power failure and systemd were not tried out. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Ludmila runs the office of a music school that lends instruments. She calls about a cello and reaches a bakery, because a phone number stood in three rows and two were corrected. The school carries the examples in SQL; the summary returns to the baker.

## Outline and content
- Why not simply a file?
  The scene, what files cannot do, Codd, SQLite and when a server is better.
- Tables and keys
  `school.sql`: schema, primary and foreign key, a partial `UNIQUE` index as a rule against two bookings.
- SQL: ask and change
  - NULL is not a value
  `GROUP BY`, `UPDATE`, `DELETE`. A comparison with `NULL` is `NULL`.
- Joins: put tables together
  `JOIN` for who has what, `LEFT JOIN` for what is free.
- Normalization: every fact once
  - The data model of Aimee
  - Your turn: a query becomes SQL
  - Copy the rest
  Three faults of the old sheet with one cause. `documents` and `words`, the figure. The reader writes `ToSQL` from a table of rules and with a given test, then commits, makes a branch, copies and reads what changed.
- Indexes: find rows quickly
  Plan and time with and without `words_by_document`, and what an index costs.
- Transactions (ACID): all or nothing
  - Two at the same time: isolation
  - A document and its words
  The swap of a violin, the four letters. `trials/lost.py`: an update that gets lost, one that is refused, one in a single step; read committed and serializable. `write` in `store.go`, one writer at a time.
- SQL injection: never paste values into a command
  `careless.go`, up to forty deleted texts. Placeholders in Go, Python and Rust, and what they cannot stand for.
- From your query language to SQL
  - The trap with the unknown date
  - When a library writes the SQL
  `ToSQL`, and a thousand random queries against the index in memory. ORM and the N+1 problem: count the queries (`trials/queries.py`), since the plan and the time with SQLite show nothing.
- Migrations: change the schema later
  - Copy first
  The column `origin`, `user_version`, a proposal that works only on an empty table, the wrong and the right copy.
- NoSQL: when a table does not fit
  Four kinds, the opposite advice, when to choose what.
- Exercise: pull the plug, then attack
  See below.

## Figures
- `data-model.svg`: the two tables of Aimee and the foreign key between them. Caption: "The inverted index has become a table. One document has many words, and each row of `words` points to one document."

## Exercise
- Part A: break off in the middle, with and without a transaction, then in Aimee itself (25 minutes)
- Part B: an injection that must fail (15 minutes)
- Part C: a migration that fails only on a table with rows (15 minutes)
- Part D: an own data model, alone (45 minutes)

## Take care
- With SQLite, N+1 queries are as fast as one. Say so, and say why a server is different.
- The folder for part A is called `five`, because @debugging uses `practice`.
- SQLite checks foreign keys only with `PRAGMA foreign_keys = ON`, in every connection, also in the command `sqlite3`.
- `NOT (date >= ?)` drops documents without a date. `Match` keeps them.
- While the service runs, new data is in the file `-wal`. A copy with `cp` lacks it.
- The library for Go carries out several commands in one string, so an injection can also delete.
- `ALTER TABLE ... ADD COLUMN ... NOT NULL` without a default works on an empty table.
- Deliver a migration once and never change it again.
- `trials/careless.go` is faulty on purpose. Try it on a copy only.

## New terms
relational database (Relationale Datenbank), primary key (Primärschlüssel), foreign key (Fremdschlüssel), schema, join (Verbund), normalization (Normalisierung), database index (Datenbankindex), transaction (Transaktion), ACID, isolation level (Isolationsstufe), SQL injection (SQL-Injection), prepared statement (Vorbereitete Anweisung), object-relational mapper (Objektrelationaler Mapper), N+1 problem (N+1-Problem), migration, NoSQL database (Nichtrelationale Datenbank)

## Sources
- E. F. Codd: "A Relational Model of Data for Large Shared Data Banks", Communications of the ACM, volume 13, number 6, June 1970, <https://web.eecs.umich.edu/~michjc/eecs584/Papers/codd_1970.pdf>
- Charles W. Bachman: "The Programmer as Navigator", Turing Award lecture 1973, Communications of the ACM, November 1973, <https://www.arabou.edu.kw/faculties/computer/Documents/ReadingList/ITC/a1973-bachman.pdf>
- SQLite, "Appropriate Uses For SQLite", <https://www.sqlite.org/whentouse.html>
- CoRecursive, episode 66: "The Untold Story of SQLite", an interview with Richard Hipp, 2021, <https://corecursive.com/066-SQLite-with-richard-hipp/>
- PostgreSQL documentation, "A Brief History of PostgreSQL", <https://www.postgresql.org/docs/current/history.html>
- SQLite, "Quirks, Caveats, and Gotchas In SQLite", <https://www.sqlite.org/quirks.html>
- SQLite, "Query Planning", <https://www.sqlite.org/queryplanner.html>
- Jim Gray: "The Transaction Concept: Virtues and Limitations", 1981, <https://www.cs.purdue.edu/homes/bb/cs542-06Spr-bb/TCVL-Gray-81.pdf>
- Theo Haerder and Andreas Reuter: "Principles of Transaction-Oriented Database Recovery", ACM Computing Surveys, volume 15, number 4, December 1983, <https://cs-people.bu.edu/mathan/reading-groups/papers-classics/recovery.pdf>
- PostgreSQL documentation, "Transaction Isolation", <https://www.postgresql.org/docs/current/transaction-iso.html>
- SQLite, "Isolation In SQLite", <https://sqlite.org/isolation.html>
- SQLite, "Write-Ahead Logging", <https://www.sqlite.org/wal.html>
- Go documentation, "Avoiding SQL injection risk", <https://go.dev/doc/database/sql-injection>
- SQLAlchemy 2.1 documentation, "Relationship Loading Techniques", <https://docs.sqlalchemy.org/en/21/orm/queryguide/relationships.html>
- SQLite, "Many Small Queries Are Efficient In SQLite", <https://www.sqlite.org/np1queryprob.html>
- SQLite, "How To Corrupt An SQLite Database File", section "Backup or restore while a transaction is active", <https://www.sqlite.org/howtocorrupt.html>
- Martin Fowler: "NosqlDefinition", <https://www.martinfowler.com/bliki/NosqlDefinition.html>
- MongoDB Manual 8.0, "Data Modeling", <https://mongodb.com/docs/v8.0/data-modeling>
