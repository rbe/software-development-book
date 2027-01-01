# Semantic search: searching by meaning

**Learning goal:** After this chapter you can build a search that finds fitting notes without the exact word, and measure its benefit.

**Prerequisites:** chapters @understanding-ai and @databases. Start with your state from chapter @secure-programs, without its folder `parts/`. You need Go, Rust with a C compiler, Python 3.12 or newer, `make`, `llama-server` from chapter @understanding-ai, 1 GB of free memory and 600 MB on the disk.

> **Tested with:** Every program, command and output was run on Ubuntu 26.04 LTS with Go 1.26.8, Rust 1.93.1, Python 3.14.4 and llama.cpp 8681, on four processor cores without a graphics card, on 29 December 2026. The model is Granite Embedding 278M Multilingual. The times come from a machine that was also doing other work. `servers.py` and the steps with Git were tried on 31 December 2026, with small programs in place of the models, and the memory of `service.py` and `aimeed` was measured the same way. On 1 January 2027, the programs also passed their tests on macOS and Windows, with small programs in place of the models. Nobody has followed the steps there by hand. A collection with more than 3,040 notes was not tried out.

## The place with the terrace: when words are not enough

Marit is standing at a tram stop with five hungry friends, and everybody is looking at Marit. "You know that place. The one with the terrace, by the water." Marit does know it. It is in Aimee. So Marit types `terrace river`, and Aimee answers: nothing found.

The note exists. It says: "Beer garden by the river. Sat outside under the chestnut trees until ten." It has a river and no terrace. Whoever wrote it was thinking of trees. Whoever is looking for it is thinking of boards and tables, and it is the same person, three months later.

Up to now, Aimee compares letters. In chapter @scoping, we typed the twenty questions of the collection as whole sentences, and it found 0 of 20. The goal for this step was 15. This chapter gets there with a model that turns texts into numbers.

Such a search fits on your own computer, and the notes stay there. An AI assistant depends on it as much as Marit does, because it cannot use a note that nobody handed to it.

## Embeddings: text as a row of numbers

A language model calculates with numbers from its first layer to its last. In chapter @understanding-ai, we were interested only in the end, the next token. Here we stop earlier and take the numbers themselves.

An **embedding** is a row of numbers that a model calculates from a text, so that texts with a similar meaning get similar rows. Such a row is called a **vector**. You can read a vector with two numbers as a point on a map: so far to the right, so far up. Ours has 768 numbers, which nobody can draw, but the arithmetic stays the same.

Where does the similarity come from? From examples again. In 2013, a group around Tomas Mikolov at Google trained vectors for single words by letting a small network predict a word from its neighbors in the text [1]. Words that occur in the same company ended up close together. Models for whole texts are trained with pairs: a title and its article, a question and its answer. The numbers are changed until partners are close and strangers far apart. Nobody decides what the 768 numbers stand for. There is no number for "outdoors".

### Three programs

Commit your work, as in section @copy-a-new-state-and-keep-your-own. Then make a branch, without the old folder `parts`:

```console {os=all}
$ git switch -c semantic-search
$ git rm -r parts
```

Copy the content of the folder `semantic-search` of the [examples](https://github.com/rbe/software-development-examples) over your `aimee`, and read what `git diff --stat` and `git status --short -uall` say. In our folder, 17 old files change and 33 new ones arrive. A line of yours that `git diff` shows with a minus, in the `Makefile` for example, you type in again. **What changed**, in reading order:

| File | What it does |
|---|---|
| `embed/service.py` | new, 117 lines: turns texts into vectors |
| `core/meaning.go` | new, 168 lines: the ways to search by meaning, by words, and by both |
| `store/sqlite/vectors.go` | new, 174 lines: keeps the vectors and compares them |
| `cmd/aimeed/learn.go` | new, 35 lines: fetches a vector for each new note, in the background |

Rename your `aimee.db`, because this chapter begins with an empty one, and work in a new terminal, in which `AIMEE_DB` is not set. Then fetch the model:

```console {os=all}
$ python3 embed/fetch.py models/granite-278m.gguf
models/granite-278m.gguf: complete and unchanged
```

It comes from the registry Docker Hub, and `fetch.py` compares its SHA-256 with the one of the file that we tested. We chose this model because its license is Apache 2.0, it was trained for twelve languages, German and French among them, and it runs on an ordinary processor [2]. In a trial with our twenty questions, three others did just as well.

Aimee is about to become several programs that talk to each other, all on your computer:

| Program | Port | What it does | Memory |
|---|---|---|---|
| `bin/aimeed` | 8080 | pages, search, database | about 40 MB |
| `embed/service.py` | 8060 | cuts notes into pieces, passes them to the model | about 30 MB |
| `llama-server` with Granite | 8091 | turns a text into numbers | keep 1 GB free |
| `llama-server` with the language model, only from chapter @answers-with-sources on | 8090 | writes answers | keep 4 GB free |

Start Granite and then the service by hand once, each in a terminal of its own, so that you have seen what they say:

```console {os=all}
$ llama-server -m models/granite-278m.gguf --alias granite-278m --embedding --port 8091
```

```console {os=all}
$ python3 embed/service.py
Turning texts into vectors on http://127.0.0.1:8060
```

`llama-server` calculates. `service.py` is ours, with about a hundred lines. It cuts notes into pieces, asks the model, and hides from the rest of Aimee which model that is. It writes nothing to the disk and nothing to a log.

From tomorrow on, one command is enough. Stop both with Ctrl and C, and let `servers.py` start them, one after the other, as soon as the one before answers:

```console {os=all}
$ python3 servers.py
Port 8091 answers.
Port 8060 answers.
Ctrl and C stops them.
```

If a server does not come up, `models/8091.log` or `models/8060.log` says why. Leave it running, open another terminal, and look at a vector:

```console {os=all}
$ python3 parts/similar.py "Where can I sit outside?" "Beer garden under the chestnut trees" "Outdoor pool" "Tax papers"
768 numbers: -0.016 0.027 -0.022 0.052 ...
0.55  Beer garden under the chestnut trees
0.67  Outdoor pool
0.44  Tax papers
```

The numbers in the first line tell you nothing. Those below compare the question with each text, and there the tax papers come last. What do they measure?

## Similarity: near means alike

![Eighteen notes as points on a plane. The two recipes lie together at the top, cafés, wine bar and beer garden at the bottom right, dentist, router, knee and car on the left. The question lies between the terrace in winter and the cafés.](../images/meaning.svg)
*Figure: Real vectors, pressed from 768 directions into the two in which these notes differ most. Nobody told the model which notes are recipes.*

Pumpkin soup and Grüne Soße lie almost on top of each other, although one note is in English and the other in German and they share no word. Pressing 768 directions into two loses a lot, so read the picture as a rough map.

A **similarity measure** turns two vectors into one number: the higher, the more alike. The usual one for texts looks only at the *direction*. If you stand at the origin and point at both, how far do your arms open? Arms in the same direction give 1, a right angle gives 0. This is called *cosine similarity*:

```python {file=parts/similar.py}
def similarity(a: list[float], b: list[float]) -> float:
    product = sum(x * y for x, y in zip(a, b, strict=True))
    return product / (length(a) * length(b))


def length(a: list[float]) -> float:
    return sqrt(sum(x * x for x in a))
```

Multiply the numbers in pairs and add up the products. Dividing by the two lengths leaves only the direction. If every vector is stored with the length 1, the division falls away. `service.py` does that, so from now on, comparing is multiplying and adding.

Now predict. Which of these is most similar to "passport"?

```console {os=all}
$ python3 parts/similar.py "passport" "Reisepass" "passeport" "password"
768 numbers: -0.023 -0.019 -0.015 0.020 ...
0.93  Reisepass
0.96  passeport
0.79  password
```

The German and the French word win against the English one that shares five letters. An edit distance, as in chapter @algorithms, would have fallen for "password".

Before you are too impressed, try this:

```console {os=all}
$ python3 parts/similar.py "Where can I sit outside?" "Where can I sit inside?" "Where can I not sit outside?"
768 numbers: -0.016 0.027 -0.022 0.052 ...
0.90  Where can I sit inside?
0.96  Where can I not sit outside?
```

The opposite is almost the same. For the model, all three are questions about sitting, and in that it is right. "Similar" means "about the same things". It does not mean "says the same", and certainly not "answers the question". Remember this when a hit looks odd.

## Cut documents into pieces

One vector stands for one text. How long may the text be? `parts/diluted.py` puts more and more other notes around the beer garden and compares the whole with "sitting outside by the river":

```console {os=all}
$ python3 parts/diluted.py collection
 0 other notes,  132 characters: 0.66
 1 other notes,  216 characters: 0.62
 3 other notes,  395 characters: 0.54
 7 other notes,  741 characters: 0.52
10 other notes, 1014 characters: 0.51
40 other notes, 2778 characters: refused, status 422
```

The more subjects a text has, the less its vector says about each of them, like a paint pot into which every color was poured. And at 512 tokens this model stops altogether. The minutes of a long meeting therefore need several vectors. They are cut into pieces, often called *chunks*.

Cut too large, and the subjects blur. Cut too small, and "Closed on Wednesdays" no longer says what is closed. We cut at the ends of sentences, up to 400 characters:

```python {file=embed/pieces.py}
    pieces = []
    first = 0
    for last in range(1, len(ends)):
        if last + 1 == len(ends) or ends[last + 1] - ends[first] > size:
            pieces.append((ends[first], ends[last]))
            # The next piece begins with the last sentence of this one.
            shared = last > first + 1 and last + 1 < len(ends) \
                and ends[last + 1] - ends[last - 1] <= size
            first = last - 1 if shared else last
    return pieces or [(0, len(text))]
```

`ends` holds the places where a sentence ends. The loop collects sentences until the next one would no longer fit. Neighbors share one sentence, so that a thought that crosses the border is whole in at least one piece. And `service.py` puts the title in front of every piece before it asks the model, because the title often names the thing that the piece only calls "it".

The 400 is a choice, and so is the shared sentence. All notes of our collection fit into one piece, so the collection cannot tell us whether 400 is good. For long documents, measure it with questions about long documents.

### Where the vectors live

The fifth step of the schema adds a table:

```go {file=store/sqlite/schema.go}
	`CREATE TABLE vectors (
		document_id INTEGER NOT NULL REFERENCES documents (id) ON DELETE CASCADE,
		piece       INTEGER NOT NULL, -- 0, 1, 2 ...
		model       TEXT NOT NULL,
		start       INTEGER NOT NULL, -- in characters of the text
		length      INTEGER NOT NULL,
		vector      BLOB NOT NULL,    -- four bytes for each number
		PRIMARY KEY (document_id, piece)
	);`,
```

A `BLOB` is a column for raw bytes. Three things here are on purpose:

- `model` is stored with each vector. Vectors of two models have nothing to do with each other, like addresses from two cities. If you change the model, Aimee calculates everything again.
- `start` and `length` say where the piece is. Its text is not stored a second time.
- `ON DELETE CASCADE` ties the vectors to the note. More about that below.

The model is slow compared with a database, so a new note is stored at once and gets its vector a moment later, from an activity in the background (`cmd/aimeed/learn.go`). Build it, and start `aimeed` with the address of the service:

```console {os="Linux, macOS"}
$ make
$ bin/aimeed user marit
$ AIMEE_NOTES=collection AIMEE_EMBED=http://127.0.0.1:8060 bin/aimeed
Watching collection: 40 notes
They belong to marit
Stored in aimee.db: 40 notes, after 25 ms
Listening on http://127.0.0.1:8080
Learned: 40 notes in 4.2 s
```

Wait for the last line. On a busy machine, ours once took over a minute for it, and until then the search by meaning knows only some of the notes and says nothing about the others.

## Vector index: find neighbors quickly

To answer a question, Aimee compares its vector with every stored one. For 10,000 vectors, that is 7.7 million multiplications. Chapter @faster gave the rule: first measure, then choose the tool.

| 10,000 comparisons | Time |
|---|---|
| the loop from `similar.py`, without the lengths | 253 ms |
| the same loop in Go | 8.6 ms |
| Rust | 1.2 ms |

The function in Rust works on sixteen numbers at a time:

```rust {file=nearest/src/lib.rs}
fn dot(query: &[f32], row: &[u8]) -> f32 {
    let mut sums = [0.0f32; LANES];
    let mut numbers = query.chunks_exact(LANES);
    let mut bytes = row.chunks_exact(4 * LANES);
    for (q, b) in (&mut numbers).zip(&mut bytes) {
        for i in 0..LANES {
            sums[i] += q[i] * number(&b[4 * i..]);
        }
    }
    let rest = numbers.remainder().iter().zip(bytes.remainder().chunks_exact(4));
    sums.iter().sum::<f32>() + rest.map(|(q, b)| q * number(b)).sum::<f32>()
}
```

A processor can multiply several numbers with one instruction. The compiler uses that only if it may add up in any order, and with rounded numbers another order gives other last digits. So it does not do it by itself. Sixteen separate sums give it permission. `row` holds the bytes as they come from the database, and `number` reads four of them.

Go calls this function through *cgo*, the way from Go to C. You know the C interface from the splitter in chapter @faster. This time Go provides the memory for the result, so nobody has to give anything back:

```go {file=nearest/rust.go}
func scores(query []float32, rows []byte, result []float32) {
	C.nearest_scores((*C.float)(unsafe.Pointer(&query[0])), C.size_t(len(query)),
		(*C.uint8_t)(unsafe.Pointer(&rows[0])), C.size_t(len(result)),
		(*C.float)(unsafe.Pointer(&result[0])))
}
```

At `unsafe`, both compilers stop checking, so `Scores` in `nearest.go` compares all lengths before. The file is used only with the build tag `rust`, which `make` sets. Without it, the loop in Go does the work, and a test compares the two.

### Do not compare with all of them

At some point even Rust is too slow. A **vector index** finds the nearest vectors without looking at all of them. The idea fits into a few lines of Python. Choose 50 vectors as centers, and put every vector into the cell of its nearest center:

```python {file=parts/cells.py}
def build(vectors, chance):
    centers = chance.sample(vectors, CELLS)
    cells = [[] for _ in centers]
    for i, vector in enumerate(vectors):
        cells[nearest(vector, centers, range(CELLS), 1)[0]].append(i)
    return centers, cells
```

A search then compares only with the centers and with the vectors in the nearest cells, as you would look for a lost key in the rooms where you have been. The neighbor may lie just behind a wall, though. We tried it with 3,040 notes: our forty and 3,000 invented ones about parcels, which `parts/parcels.py` writes.

| Cells opened | Of the ten nearest, found | Comparisons |
|---|---|---|
| 1 | 7.2 | 125 |
| 3 | 9.1 | 250 |
| 10 | 9.8 | 686 |
| all 50 | 10.0 | 3,090 |

You pay for speed with neighbors that are missed, and nobody gets a message about it. An index over words, as in chapter @data-structures, finds everything. A vector index finds *nearly* everything. Real ones are cleverer. A common one, HNSW, links each vector with near ones and searches along these links, from a coarse layer down to a fine one [3].

Does Aimee need one? With all 3,040 notes, a search by meaning took between 90 and 180 milliseconds, and most of that was not the comparing: ten thousand comparisons take one millisecond. So Aimee compares with all vectors, and it has no index that could miss something. The decision, and when to think again, stands in `docs/decisions/0006-vectors-beside-the-notes.md`.

## Hybrid search: words and meaning together

Now Marit's question. Log in as in chapter @login, open the search page, choose "meaning" and type:

> Where was that place with the terrace by the water?

First come the boards of the terrace that need oil, with 0.66, and then the beer garden. It is in second place. Leave out the question mark, and it is first:

| Without the question mark | Score |
|---|---|
| Beer garden by the river | 0.647 |
| Terrace boards | 0.645 |
| Café on the roof | 0.638 |

We had chosen this question as the showpiece of the chapter. With a real model, it hangs on a punctuation mark. The question really does speak of a terrace, and one note is about nothing else. For Marit it is enough: a look at five hits, and the friends are on their way.

Where does the meaning lose, then? Three more questions:

| Question | First hit | What is wrong |
|---|---|---|
| Which café has no terrace? | Café on the roof, 0.77 | it has one. A "no" hardly changes the vector |
| Where is my umbrella? | Car, 0.63 | no note knows. The nearest neighbor is always somebody |
| `terrace since:2026-05` | not possible | dates and `not` belong to the query language |

The second line has a tempting repair: show nothing below a certain score. But the umbrella gets 0.63 with a wrong note, and "What do I do when the internet is gone?" gets 0.62 with the right one. There is no border between them. With words, "nothing found" is an honest answer. This search cannot give it.

The word search is good where this one is weak: exact names, dates, and the certainty that nothing is there. A **hybrid search** asks both and joins the answers. Here the words of the question are linked with "or", and rare ones count most.

But how do you join them? One search says 0.65, the other 0.17, and these numbers have nothing in common. Three researchers at the University of Waterloo and Google proposed in 2009 to forget the scores and use only the *places* [4]: place 1 in a list is worth 1/61, place 2 is worth 1/62, and so on. A note in both lists gets the sum.

```go {file=core/meaning.go}
			for place, hit := range hits[:min(len(hits), counted)] {
				hit.Score = 1 / float64(61+place)
				if other, twice := joined[hit.Source]; twice {
					other.Score += hit.Score
					hit = other
				}
				joined[hit.Source] = hit
			}
```

The 60 comes from their paper. It keeps a first place in one list from outweighing everything else, and the authors found that the exact value matters little. `counted` is ours: only the first five of each list take part, because the end of the word list consists of notes that share a "the" with the question.

On the search page, "words and meaning" is now the first choice. Programs that ask `/search` get the old search unless they say `by=both` or `by=meaning`. If the model does not answer, these two say so with status 503, and the search for exact words goes on working.

The vectors give us something else for free. In chapter @smalltalk, a prototype showed related notes by counting shared words. Now the page of a note shows the three nearest. Beside the beer garden stand the plan for the garden, the wine bar and the hike to the mill, and beside the Grüne Soße stands the pumpkin soup.

The word search is not outdated by this. Behind many search fields stands *Lucene*, a library that Doug Cutting wrote in spare time, in late 1997 and early 1998 [5]. It was a fifth search engine after four others, two of them at Xerox and one each at Apple and Excite. In April 2000 it was given to everybody, and the search server Elasticsearch builds on it [6]. At its heart is what Aimee has had since chapter @data-structures: a map from each word to its places.

## Precision and recall: measure how good it is

So far we have looked at single questions, and that is how you fool yourself. You remember the hits that shine. So take all twenty questions, whose answers somebody wrote down beforehand.

Two numbers describe a list of hits:

- **Recall:** of all the right notes, how many are in the list?
- **Precision:** of the notes in the list, how many are right?

Each is easy to get alone. Show all notes, and the recall is perfect. Show only one when you are quite sure, and the precision is. So always give both. Testing a search with fixed questions and known answers is older than the computer on your desk: from 1958 on, the librarian Cyril Cleverdon compared ways to index papers like that, at a college of aeronautics in Cranfield [7]. Our `questions.tsv` is a small grandchild of that.

We look at the first five hits, because the language model of the next chapters will get no more than five. `clients/evaluate.py` sends every question to the running Aimee. It needs the ticket from a login:

```console {os="Linux, macOS"}
$ A=http://127.0.0.1:8080
$ curl -s -c marit.cookies -d name=marit --data-urlencode 'password=...' $A/login
$ export AIMEE_SESSION=$(awk '/session/ {print $7}' marit.cookies)
$ python3 clients/evaluate.py collection/questions.tsv
way      typed in    first   recall  precision
best     words       19/20    19/22     19/19
best     question     0/20     0/22      0/0
words    question    11/20    17/22     17/95
meaning  question    19/20    21/22     21/100
both     question    17/20    22/22     22/100
```

`best` is the old search, once with words chosen by somebody who knows the notes, and once with the question as it stands. `first` counts how often a right note came first. There are 22 right notes for the 20 questions.

Before you read on: which way would you give to Marit?

The meaning wins clearly over the words, 19 to 11, and the goal of 15 is reached. The mixture puts a right note first *less* often than the meaning alone. Common words of the question pull in notes such as the "Plan for the garden". The praise that hybrid search gets everywhere is not true for our forty notes, at least not in this column.

In the next column, it is ahead: it is the only one that finds all 22, also for the three questions that chapter @first-tests marked as expected failures. (In `test_questions.py` they stay marked, because that file tests the word search in Python, which has not changed.) The missing note is the one about the telescope for Emil. It says neither "Emil" nor "birthday", and the meaning puts it in place 12. The words found it because it shares one word with the question: "for". That is luck, and the table counts it like a success. So look at the hits themselves, and not only at the sum. `--misses` prints them for each question whose first hit was wrong.

The precision is poor everywhere. It has to be: with five hits and mostly one right note, more than 22 of 100 is impossible. A number needs its ceiling beside it.

### Twenty questions are few

We chose the five in `counted` after we had seen this table. That is how you fit a program to its test, and it makes 22 of 22 worth less. So we then wrote ten new questions, single words and sentences, one in German, and ran them once with our forty notes and once with the 3,000 parcels added. We also asked for twenty parcels by their number:

| A right note first | Meaning | Both |
|---|---|---|
| the twenty questions | 19 of 20 | 17 of 20 |
| ten new ones | 10 of 10 | 8 of 10 |
| ten new ones among 3,040 notes | 7 of 10 | 8 of 10 |
| twenty parcel numbers among 3,040 notes | 19 of 20 | 20 of 20 |
| **right notes among the first five, all four together** | **60 of 64** | **63 of 64** |

We had expected the meaning to fail at numbers. It got 19 of 20. We had expected the mixture to win everywhere. It does not. With few notes, the meaning alone is better at the top. Among many, where a name such as "Emil" is one of thousands, the words help. We decided for the mixture, because a language model reads all five notes and does not mind their order. If you only ever look at the first hit in a small collection, choose the other one. Differences of one or two questions prove little either way.

> **Remember:** Measure on your own notes, with questions written before the search was built. And write down the results that you did not want.

## Personal data, and deleting for real: note, index, embeddings

Marit has written another note, after a talk on the stairs:

> Second floor. The neighbor has lost the job at the bakery. Told me in confidence.

No name anywhere. Still, everybody in the house knows who is meant. **Personal data** is, in the words of the European data protection law, "any information relating to an identified or identifiable natural person" [8]. Identifiable is enough. A floor and a bakery will do.

Is the vector of this note personal data too? It consists of 768 numbers that nobody can read. But ask "Who is unemployed?" and it leads straight to the neighbor. In 2023, researchers went further and trained a program to turn embeddings back into text. For texts of 32 tokens, it recovered 92 percent word for word [9]. That was for certain models and short texts. Our note is a short text.

So treat a vector like the note from which it was made: same owner, same protection, same end. In our database, a search by meaning compares only vectors of the person who asks. `docs/threats.md` has a new line for it, and a test with two users.

A week later the neighbor asks Marit to forget the whole thing. The law gives people such a right in many cases, against companies and offices [10]. A private notebook is usually not meant by it, and this is no legal advice. Marit simply wants to keep a promise.

### Where the note is

Marit presses "Delete this note". What is left? In which of these places would you have looked?

| Place | What happens there now |
|---|---|
| table `documents` | the row goes |
| tables `words` and `vectors` | their rows go with it, through `ON DELETE CASCADE` |
| the calculation of a vector that is just running | its result is thrown away |
| the *file* of the database | overwritten with zeros |
| undo, in the memory of `aimeed` | until you log out or `aimeed` stops |
| the model server's memory | may hold the last texts until others take their place |
| the log of `aimeed` | the name of a deleted file stays, and the name contains the title |
| another device with `aimee-sync` | goes at the next exchange, and only for notes with a file |
| copies and backups | **still there** |

The third line is a race, and it was a real danger here. The background activity reads a note, and the model calculates. In this second, Marit deletes. If the finished vector were stored now, the deleted note would be back in part. So `Learned` looks again, in the same transaction that stores the vector:

```go {file=store/sqlite/vectors.go}
	// The model took its time. Is the note still there, and does it still say the same?
	var id int64
	err = tx.QueryRow("SELECT id FROM documents WHERE owner = ? AND name = ? AND title = ? AND text = ?",
		note.Owner, note.Name, note.Title, note.Text).Scan(&id)
```

The foreign key would stop a vector without a note. It would not stop a vector of the *old* text for a changed one.

### The file remembers

The fourth line surprises most people. With Aimee as it was in chapter @secure-programs, we added the note, deleted it and searched for "confidence": no hits. Then we stopped `aimeed` and looked for the word in the raw bytes of the file:

```console {os=all}
$ python3 parts/traces.py confidence aimee.db
aimee.db: 3 times
```

SQLite marks the space of a deleted row as free and leaves the bytes where they are, until something else needs the place. This is normal, it is fast, and file systems do the same with deleted files. Two settings change it. The first is in the list of `Open`: `secure_delete(1)` makes SQLite overwrite deleted content with zeros [11]. The second is needed because of the log of changes from chapter @databases, the file `aimee.db-wal`, in which the old pages also stand. After each deletion, `wipe` moves its content into the database and cuts it to length 0:

```go {file=store/sqlite/sqlite.go}
	if err := s.db.QueryRow("PRAGMA wal_checkpoint(TRUNCATE)").Scan(&busy, &pages, &moved); err != nil {
		log.Println("The log of changes is not empty:", err)
	}
```

Now the proof, with the new Aimee. `$A` and the cookies are those from above, and the name of the note begins with your date:

```console {os="Linux, macOS"}
$ curl -s -b marit.cookies -H 'Content-Type: application/json' -d '{"title":"Second floor","text":"The neighbor has lost the job at the bakery. Told me in confidence."}' $A/notes
{"name":"2026-12-29-second-floor.txt"}
$ curl -s -b marit.cookies "$A/search?by=meaning&q=Who+is+unemployed"
{"query":"Who is unemployed","hits":[{"source":"2026-12-29-second-floor.txt", ...
$ python3 parts/traces.py confidence aimee.db aimee.db-wal
aimee.db: 3 times
aimee.db-wal: 0 times
$ curl -s -b marit.cookies -X POST $A/note/2026-12-29-second-floor.txt/delete
$ curl -s -b marit.cookies "$A/search?by=meaning&q=Who+is+unemployed"
{"query":"Who is unemployed","hits":[{"source":"2026-01-19-dentist.txt", ...
$ python3 parts/traces.py confidence aimee.db aimee.db-wal
aimee.db: 0 times
aimee.db-wal: 0 times
```

The first look, with "3 times", is as important as the last. Without it, a typing mistake in `confidence` would also give 0 and look like success. The test `TestNothingIsLeftInTheFiles` does the same for the title, the name, the words and the bytes of the vector. If you take away one of the two settings, it turns red.

What was deleted *before* this change is still in your file. Stop `aimeed` and let SQLite write the file anew, once: `sqlite3 aimee.db VACUUM`.

> **Careful:** "Deleted" is a statement about all copies. A backup from yesterday still has the note, and whoever restores it brings the note back.

What to do about that is a question of how long you keep backups, and chapter @operations takes it up. For your own plan, a table like the one above is a good start: every place, and when the note leaves it. The disk below keeps secrets of its own; there, only encryption helps. The chapter ["Data Protection in the Office"](https://github.com/rbe/security-book/blob/main/chapters/data-protection/content/data-protection.md) of the Security Book shows such a plan for a company, with deadlines.

## Exercise: twenty questions, and one note that has to go

### Part A: bet first (20 minutes)

Write down ten questions about the collection, with the names of the right notes, in a file like `questions.tsv` (the columns are separated by tabs). Use at least two single words, one question with "not", and one in another language. Beside each, note which way will put the right note first: words, meaning, both or none.

Then run `clients/evaluate.py` on your file, with `--misses`. Where was your bet wrong?

### Part B: move one screw (20 minutes)

In `core/meaning.go`, set `counted` to 10, build, and measure the twenty questions and your ten. Is the program better now? Write the answer in one sentence that would convince somebody who hopes for the opposite.

### Part C: delete, and prove it (20 minutes)

Add a note of your own with a rare word in the browser. Prove that both kinds of search find it, delete it, and prove that neither does. Then find the word in the one place where it still is, without a program. Make it disappear there too.

### Part D: alone (20 minutes)

Somebody proposes: "Let us store each question with its vector, so that repeated questions are answered faster." List what this adds to the table of places, and what would have to happen when Marit deletes the note about the second floor. Would you build it?

<details>
<summary>Hints for the solution</summary>

**Part A.** The question with "not" usually finds the notes that it wanted to exclude. A single rare word is found by both.

**Part B.** With 10, the mixture had a right note first in 16 of the twenty questions instead of 17, and 21 of the 22 right notes among the first five instead of all. One question more or less is no proof. If your ten say the opposite, you have learned that the difference is small.

**Part C.** The place is the search page: "Bring back: ...". Log out, and it is gone. If `traces.py` finds the word 0 times *before* you delete, you have mistyped it, or you are looking at another database.

**Part D.** A question can say more than a note: "Who is unemployed on the second floor?" So there is a new table with personal data, with an owner, a deadline and its own line in `docs/threats.md`. Stored answers contain excerpts of notes, so they must go with each note that they quote. The model needs about 40 milliseconds for a question on a quiet machine. That is little gain for so many duties.

</details>

### How to check your solution

- `make test` is green, and red as soon as you remove `, "secure_delete(1)"` in `store/sqlite/sqlite.go`.
- Your table for Part A has at least one line in which the meaning loses. If it has none, ask harder questions.
- For Part C you have four outputs: found and not found, each for words and for meaning, and the numbers of `traces.py` before and after.
- Counter-check: stop `servers.py`. The search by meaning says that it does not answer, and the search for exact words still works.

Before you close the folder, write a note about what surprised you today, into your own folder of notes: `python3 aimee.py add ...`. In chapter @one-weekend, you search these notes.

## Summary

- An embedding turns a text into a vector. Texts about the same things point in similar directions, also across languages.
- Similar is not the same as right. A "not" hardly counts, and there is always a nearest neighbor, even if no note has the answer.
- One vector for one subject: cut long texts into pieces.
- Compare with all vectors as long as that is fast enough. An index is faster and misses some.
- Measure recall and precision with questions that were written before. In our case, the meaning alone was better at the top of a small collection, and the mixture found more of the right notes.
- A vector is as private as its note. Deleting means every place: rows, words, vectors, the bytes in the file, undo, other devices, copies.

The six from the tram stop arrived at half past eight. The beer garden takes cash only. That was in the note too, and Marit had read only the title.

### Review questions

1. Why does "password" come out less similar to "passport" than "Reisepass" does?
2. A search by meaning returns five notes for "Where is my umbrella?" What does that say about the umbrella?
3. You exchange the model for a better one. Why can you not keep the old vectors?
4. A search shows all forty notes for every question. What are its recall and its precision?
5. Why must a program check after the calculation of a vector whether the note still exists?
6. No search finds a deleted note any more. Name three places where its text may still be.

<details>
<summary>Answers</summary>

1. The model was trained on what texts are about, and not on their letters. The two words for the document occur in the same surroundings.
2. Nothing. The nearest neighbors are returned however far away they are.
3. Each model has directions of its own. Comparing vectors of two models gives numbers without a meaning.
4. The recall is perfect, because every right note is in the list. The precision is about 1 in 40.
5. In the meantime somebody may have deleted or changed it. Without the check, data of a deleted text would come back.
6. For example: free space in the database file, the log of changes, the memory for undo, another device, a backup.

</details>

### New terms

embedding, vector, similarity measure, vector index, hybrid search, precision, recall, personal data. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee now finds five notes for a whole sentence, and Marit still has to read them. A language model could do that and answer in one sentence: cash only. It could also invent the opening hours. In chapter @answers-with-sources, the model gets the five notes, and ordinary code checks whether it kept to them.

## Sources {-}

1. Tomas Mikolov, Kai Chen, Greg Corrado, Jeffrey Dean: "Efficient Estimation of Word Representations in Vector Space", 2013, <https://arxiv.org/abs/1301.3781>
2. Docker Hub, "ai/granite-embedding-multilingual", <https://hub.docker.com/r/ai/granite-embedding-multilingual>; IBM Research: "Granite Embedding Models", 2025, <https://arxiv.org/abs/2502.20204>
3. Yu. A. Malkov, D. A. Yashunin: "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs", 2016, <https://arxiv.org/abs/1603.09320>
4. Gordon V. Cormack, Charles L. A. Clarke, Stefan Büttcher: "Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods", SIGIR 2009, <https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf>
5. Jakarta Lucene, "Who We Are", the early page of the project, in a copy at Stanford, <https://web.stanford.edu/class/cs276a/projects/docs/lucene/whoweare.html>
6. Elastic: "Celebrating Lucene", <https://www.elastic.co/celebrating-lucene>
7. Stephen Robertson: "On the history of evaluation in IR", Journal of Information Science, 2008, preprint, <https://www.staff.city.ac.uk/~sbrp622/papers/JIS_history_preprint.pdf>
8. Regulation (EU) 2016/679 (General Data Protection Regulation), article 4, <https://gdpr-info.eu/art-4/>
9. John X. Morris, Volodymyr Kuleshov, Vitaly Shmatikov, Alexander M. Rush: "Text Embeddings Reveal (Almost) As Much As Text", EMNLP 2023, <https://aclanthology.org/2023.emnlp-main.765>
10. Regulation (EU) 2016/679, article 17, <https://gdpr-info.eu/art-17/>
11. SQLite, "Pragma statements", sections "secure_delete" and "wal_checkpoint", <https://www.sqlite.org/pragma.html>, read in Ubuntu's package `sqlite3-doc`

Marit, the friends and the neighbor are invented. The answers of the model are not.
