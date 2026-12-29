# How the code of Aimee fits together

Several chapters are written at the same time. This file fixes what one chapter hands to the next, so that the reader can go on with their own code. A chapter may add to it. If a chapter must change something here, change it here first and check the chapters that use it.

## Where the code is

- `chapters/LABEL/code/` holds everything a reader has at the end of the chapter: the complete programs, small enough to read, and `test.py`. `make code` collects these folders for the repository [software-development-examples](https://github.com/rbe/software-development-examples).
- A block in the text with `{file=NAME}` is an exact excerpt of `code/NAME`: whole lines, in one piece. `make check` compares them. A broken, older or shortened version has no `file`.
- `code/test.py` needs only the standard library of Python and the languages of the chapter. It copies the programs to a temporary folder, runs them there, compares the results with what the chapter prints, and ends with an error if something differs. If a tool is missing, it says so and ends with code 77. It passes on Linux. Where it cannot run on macOS or Windows, it ends with 77 there and says why.
- A chapter starts from the code of the last chapter that had Aimee and copies the parts it needs. Its text says so: "Start with your state from chapter ...".

## The collection

`collection/` holds the invented notes of the book. `make code` copies it to the repository of the programs. It never changes to make a search look better.

- One note per file, `.txt` or `.md`, UTF-8. The first line is the title, an empty line follows, then the text. File names begin with the date of the note: `2026-05-14-beer-garden.txt`.
- `collection/questions.tsv` has questions with known answers: question, words for a word search, file names of the right notes. Tests and evaluations use it.
- Readers keep their own notes in their own folder `notes/`, which Git ignores.

## Part I: the command line, in Python

| From chapter | State |
|---|---|
| @first-program | `aimee.py`, `aimee.go`, `aimee.rs`: ask for one note, append it to `notes.txt` |
| @building-blocks | `python3 aimee.py TEXT...`, or it asks; refuses an empty note; says how many notes there are. Go and Rust only in small examples of their own |
| @functions-and-lists | commands `add TEXT...`, `list`, `find WORD`, `words`. Functions `read_notes()`, `add_note(text)`, `find(notes, word)`, `count_words(notes)`, and the helpers `clean_word(word)` and `split_words(text)`, which the module `text.py` replaces later. One line of `notes.txt` is one note |
| @numbers-and-text | module `text.py` with `normalize(text)` (Unicode NFC, then `casefold`) and `split(text)`, which returns the normalized words. A note may begin with a date `2026-05-14` |
| @files-and-errors | module `notes.py`: `read_folder(folder)` reads all `.txt` and `.md` files of a `Path` and returns `notes, problems`: a map from file name to text, sorted by name, and a list of messages about unreadable files; `aimee.py` prints those to standard error and goes on. `save(path, text)` writes safely with a temporary file and a rename. `title_of(text)`, `date_of(text)`, `new_path(folder, title)`. The folder is an option in front of the command: `python3 aimee.py --notes collection find terrace`, by default `notes`. `find(notes, word)` returns file names. `notes.txt` is retired |
| @memory | `splitter/`: `split.c`, which crashes at a long word, and `split.rs`, which reads text from standard input and prints one normalized word per line. A Cargo project only from @faster on |
| @data-structures | module `index.py`: `build(notes)` returns a map from each word to the set of names of the notes with it; `lookup(index, words)` returns the set of the names of the notes with all words; the words must come from `split`. `search WORD...` replaces `find` |
| @types | `model.py` with frozen dataclasses `Note(name, date, title, text)`, `Document(name, title, text)` and `Hit(source, score, excerpt)`; a hit with an empty source raises `ValueError`. In `notes.py`, `date_of(text)` returns `datetime.date` or `None`, and `entry_of(name, text)` a `Note` or a `Document`. The maps of notes and the index stay `dict[str, str]` and `dict[str, set[str]]`. `search(notes, index, words)` in `aimee.py` returns a list of `Hit` in the order of the names. Type hints in all modules, checked with `mypy --strict aimee.py` |
| @algorithms | `ranking.py`: `rank(notes, index, words)` returns a list of `Hit`, best first, with TF-IDF; `similar(word, known_words)` finds words at an edit distance of 1. In `aimee.py`, `correct(index, words)` replaces `search`: an unknown word with exactly one similar word is replaced, and Aimee says so |
| @styles | the functional version of the search stays: every function in `ranking.py` is pure. `correct(index, words)` moves there from `aimee.py` and returns `(words, messages)`; `aimee.py` prints the messages. Side effects only in `aimee.py` and in `read_folder`, `new_path` and `save` of `notes.py` |
| @declarative | a side experiment, `related.pl` and `related.sql`; `aimee.py` stays the same |
| @first-tests | the modules stay as they are. New: `test_text.py`, `test_ranking.py`, `test_questions.py` (the collection; three questions are expected failures), `test_aimee.py`, `test_add.py`, and `faults.py`, which puts known faults into a copy and counts how many the tests find. `python3 -m pytest` runs all tests |
| @versions | the folder becomes a Git repository, with `.gitignore` for `notes/`. New: `README.md`, `test_more.py` (two tests from the exercise of @first-tests), a `USAGE` with one line per command in `aimee.py` and a test for it. The commands stay the same. `history.py` belongs to the exercise and not to Aimee |

At the end of part I, the folder `aimee/` holds `aimee.py`, `text.py`, `notes.py`, `index.py`, `model.py`, `ranking.py`, the tests and `splitter/`.

## Part II: a service, in Go

One Go module, `example.org/aimee`. A folder appears when a chapter needs it:

| From chapter | State |
|---|---|
| @query-language | package `query`: `Parse(text) (Node, error)`; an error has the position. The error is a `*query.Error{Position, Message}`, counted in characters from 1; `Explain(text)` adds the query with a mark. Node types `Word{Text}`, `And{Left, Right}`, `Or{Left, Right}`, `Not{Inner}`, `Since{Date}`, `Before{Date}`; `Match(node, note) bool` with `NewNote(date, text)`; `String()` prints the tree in one line, which `Parse` reads again. `Split(text)` gives the normalized words. Words next to each other mean `and`. `since:2026-05` includes that month, `before:2026-05` ends before it. `cmd/aimee-query` reads the folder of notes and prints one name per line, with `--tree` in place of the folder the tree; `aimee.py search` calls `bin/aimee-query` and puts the names in order with `order` from `ranking.py` |
| @racket | a side experiment in its own folder `racket/` beside `aimee/` |
| @source-to-machine | `Makefile`: `make` builds everything into `bin/`, `make test` tests everything |
| @faster | `splitter/` becomes a Cargo project, a Rust library with a C interface. `make` builds it as `bin/splitter.so` (this name on every system; `bin/split` is gone), and `text.py` loads it with `ctypes`; without it, `python_split` in `text.py` does the work. `bench.py` compares commands or functions, `big.py FOLDER NUMBER` makes a big folder of invented reports |
| @operating-system | `cmd/aimeed` watches the folder of notes by looking at intervals, prints new, changed and deleted notes, and stops cleanly at a signal. Settings are environment variables: `AIMEE_NOTES` (default `notes`), `AIMEE_INTERVAL` (default `2s`). Package `watch`: `Look(folder) (State, error)`, `Compare(old, now) []Change` with `Change{Kind, Name}`, and `Folder(ctx, folder, every, old, report) error`, which returns nil when `ctx` ends; with a nil `old`, all notes are reported as `new`. `deploy/aimeed.service` runs it under systemd as user `aimee` on `/srv/aimee`, `deploy/fence.conf` takes away the rights it does not need; its `PrivateNetwork=yes` must go in @networking |
| @concurrency | joins the states of @faster and @operating-system. Package `reader`: `Read(ctx, folder, names, workers, use)` hands each `Document{Name, Text, Err}` to `use`, which several workers call at the same time. Package `index`: `New() *Index` with `Put(name, text)`, `Delete(name)`, `Len()` and `Search(node) []string`, which returns sorted names; safe for several goroutines. `query.DateOf(name)` was `dateOf` in `cmd/aimee-query`. `aimeed` indexes all notes at the start, keeps the index up to date and answers one query per line from standard input, until @networking gives it HTTP. Setting `AIMEE_WORKERS`, by default the number of cores. `make race` runs the Go tests with the race detector |
| @networking | `aimeed` answers on `127.0.0.1:8080`: `GET /search?q=...` and `GET /notes/{name}` return JSON, `POST /notes` stores a note and never replaces one. A search returns `{"query":..., "hits":[{"source":..., "title":..., "score":..., "excerpt":...}]}`, a note `{"name", "title", "text"}`, an error `{"error", "position"}`. Timeouts, limits on size. Package `api` is the HTTP part: `New(notes) http.Handler`, `Serve(ctx, listener, handler)`, and the interface `api.Notes` with `Search(node) ([]Hit, error)`, `Get(name) (Note, error)` and `Add(title, text) (name, error)`. Package `folder` implements it with files and the index, @databases with a database. New: `index.Rank(node)`, `index.Text(name)`, `query.Wanted(node)`, `clients/`, `trials/`. Setting `AIMEE_PORT`, but none for the address |
| @databases | SQLite through `modernc.org/sqlite`. Package `store`: tables `documents(id, name, title, text, date, origin)`, where `text` is without the title, `date` may be `NULL` and `origin` is `folder` or `network`, and `words(word, document_id, count)`. `Open(path) (*Store, error)` runs the missing steps of the list `migrations`; a change of the schema is a new step at its end. `*Store` implements `api.Notes` (`Search`, `Get`, `Add`) and has `Put(name, text)`, `Delete(name)`, `Files()`, `Len()` and `Close()`. `query.ToSQL(node) (string, []any)` returns a condition on `documents` with placeholders only. Setting `AIMEE_DB`, by default `aimee.db`. A note from `POST /notes` is only in the database and has no file. The package `folder` is gone; `index` stays as a twin for the tests |
| @web-application | package `web`: `New(store, address, other) (http.Handler, error)` has the pages `/`, `/note/{name}`, `/new`, `/login`, and puts the login in front of the interface of `api` too, which stays as it is: without a session, `401`. `Hash` and `Check` for passwords (Argon2id), a limiter in memory, `NewOther(issuer, id, secret, address)` for a login by OpenID Connect. New in `store`: the tables `users`, `tokens` (sessions and devices, as hashes) and `identities`, and `SetUser`, `User`, `UserByToken`, `UserByIdentity`, `Connect`, `NewToken`, `DropToken`. `bin/aimeed user NAME` makes a user or changes the password. Every user sees all notes. Settings `AIMEE_ADDRESS` (as the browser sees it; other `Host` headers are refused), `AIMEE_OIDC_ISSUER`, `AIMEE_OIDC_ID`, `AIMEE_OIDC_SECRET`. `clients/ask.py` takes the cookie from `AIMEE_SESSION`. `trials/provider` is an identity provider for practice |
| @clean-code | the Python search from part I, with the same behavior: `ranking.py` gets docstrings, `test_ranking.py` a test for equal scores. New: `compare.py MODULE` compares `ranking.py` with an older version, and `README.md`. The messy and the other versions are only for this chapter |
| @coding-with-ai | package `importer`: `Import(name string, data []byte) ([]Note, error)` chooses by the ending of the name and returns all notes of a file or an error that begins with the name; it reads and writes no file. `Note{Date, Title, Text string}`, the date as `2026-05-14` or empty. Behind it `Markdown(text) (Note, error)`, `CSV(text) ([]Note, error)` and `ICS(text) ([]Note, error)`, chosen by a `switch` that @design-patterns may turn into a registry. `FileName(note) string` makes a safe file name. `cmd/aimee-import FOLDER FILE...` writes each note as a `.txt` file and never replaces one. `ranking.py` joins `order` from @query-language with the docstrings of @clean-code |
| @design | packages `importer`, `store`, `search`, `web`; a document passes the states `new`, `read`, `indexed`, `searchable`, or ends in `failed` |
| @solid | interfaces `store.Reader` and `store.Writer`; a store in memory and one in SQLite pass the same contract test |
| @design-patterns | registry of importers, strategy for the search, visitor for the tree, decorator that measures, undo of a deletion |
| @architecture | package `core` without a word about database or web; adapters outside; decision records in `docs/decisions/` |
| @distributed-systems | package `sync`: every change has an id and a version per device; a change delivered twice has one effect; of two conflicting changes, both are kept |
| @debugging | a prepared fault in the search, not carried over |
| @other-peoples-code | an importer for PDF behind an adapter |
| @secure-programs | an owner for every document, on top of the table `users` from @web-application; every query carries the user |

## Part III: AI and the cloud

| From chapter | State |
|---|---|
| @understanding-ai | `wordmodel.py`, a side experiment |
| @semantic-search | `embed/`: a small service in Python that turns texts into vectors with a local model; table `vectors`; search by word, by meaning, or both |
| @answers-with-sources | `POST /ask`: the model gets the hits and must name its sources. The way to a model is one small Go interface, so that a local and a rented model can be exchanged |
| @ai-agents | `cmd/aimee-mcp`: an MCP server with `search` and `read_note`, read-only; reminders for dates, built by an agent |
| @containers | one image each for service and AI part, `compose.yaml`, a volume for the data |
| @cloud, @delivery, @operations | the same images in public with the invented collection, a pipeline, metrics, alarms and backups |

Local models make every example in part III repeatable without an account. Rented services appear behind the same interface. Prices and names of models carry a date and a source.
