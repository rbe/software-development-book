# Data structures: arrays, lists, hash tables, trees, graphs

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can choose a fitting data structure for a task and justify the choice with a measurement.
- **Prerequisites:** chapter @memory. You need your folder `aimee` with the state of chapter @files-and-errors and the folder `collection` in it. Go and Rust are needed only in the sections on [records](#records-and-structs-fields-that-belong-together) and [arrays](#arrays-and-dynamic-lists), and Go for one part of the exercise.
- **Why it matters:** Alone: the right structure saves more work than any later improvement. With AI: you can prescribe the structure and its promise instead of taking the first one offered.
- **Languages:** Python leads. Go shows a struct and a panic beyond the end, Rust `get` with `Some` and `None`. C only in a table.
- **Aimee:** before: the state of chapter @files-and-errors with `find WORD`. After: the module `index.py` with `build(notes)` and `lookup(index, words)`, which returns a set of names; `search WORD...` replaces `find`.
- **Security Book:** `cryptography`: the hash function as a fingerprint, and why the one in a hash table will not do. In the section on hash tables.
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, Go 1.26.8, Rust 1.93.1). The machine is named for the times. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Aunt Ottilie's garden diary, ten thousand pages, and the question when there was hail. The summary returns to it: the notebooks have had an index on their last page all along.

## Outline and content
- Ten thousand notes: when a list gets slow
  `measure.py`, `slow.py`: ten times the notes, ten times the time.
- Records and structs: fields that belong together
  `namedtuple`, `struct` in Go. Record or map.
- Arrays and dynamic lists
  Calculate the address. A growing list, `getsizeof`. Costs at the front and at the end. Access beyond the end in four languages.
  - Beyond the end
- Linked lists
  Pairs in Python. Cheap at the front, slow to reach a place.
- Stacks and queues
  `list`, `deque`. A queue that grows without end.
  - First the smallest: the heap
    `heapq` as a priority queue: urgent jobs, the ten best hits. Half-order is the price. Not the heap of chapter @memory. Chapter @information uses it for Huffman's codes.
- Hash tables: what is inside a map
  `buckets.py`, collisions, growing. Keys must not change. No cryptographic hash function.
  - Keys must not change
  - No fingerprint
- Sets: every value once
- Trees
  Folders and recursion.
  - A tree for searching
    `search_tree.py`: insert, contains, walk in order. `assert` is explained here once. Balanced and degenerate (sorted input), measured, planting included, because sorted input makes that slow as well, and one row beside list and hash table.
- Graphs
  A map of lists, the shortest way with a queue, and the memory of visited places.
- Build an inverted index for the notes
  `index.py`, `search` in Aimee, and what the index costs.
  - Aimee gets `search`
  - What the index costs
- Abstract data types: what a structure promises
  Barbara Liskov. The promise and the stored form.
- Which structure for which task?
- Exercise: with and without the index

## Figures
- `hash-table.svg`: the way from the key to the bucket. Caption: "The key itself says where to look. In the red buckets two keys have met, and there the program has to compare them."
- `index.svg`: the way from the word to the notes. Caption: "The search jumps to the word and finds the names there. How many other notes exist makes no difference."
- `balanced-tree.svg`: the same seven words in a balanced tree and in a degenerate one. Caption: "Left, the words came in mixed order, and no search needs more than three looks. Right, they came sorted, and the tree is a linked list in disguise."

## Exercise
- Part A: estimate (10 minutes)
- Part B: measure at three sizes, after checking that both ways agree (25 minutes)
- Part C: a word that is everywhere (15 minutes)
- Part D: when the index pays off (10 minutes)
- Part E: a set in Go, `unique` with a given test (20 minutes). `unique.go` is the start, `unique_solution.go` the solution

## Take care
- Aimee builds the index at every start, so a single search gains nothing. Say so.
- `lookup` expects words from `split`, and returns a copy.
- `hash` of a string differs at every start of Python, and so does the order of a set of strings.
- Times differ between machines. The text names ours.

## New terms
data structure (Datenstruktur), record (Datensatz), struct, array (Feld), linked list (Verkettete Liste), stack (Stapel), queue (Warteschlange), priority queue (Prioritätswarteschlange), hash table (Hashtabelle), cryptographic hash function (Kryptografische Hashfunktion), set (Menge), tree (Baum), search tree (Suchbaum), graph, inverted index (Umgekehrter Index), abstract data type (Abstrakter Datentyp)

## Sources
- Python documentation, "Design and History FAQ", <https://docs.python.org/3/faq/design.html>
- Rust documentation, standard library, `LinkedList`, <https://doc.rust-lang.org/std/collections/struct.LinkedList.html>
- Python documentation, "collections: Container datatypes", <https://docs.python.org/3/library/collections.html>
- Python documentation, "heapq: Heap queue algorithm", <https://docs.python.org/3/library/heapq.html>
- Michael Pratt: "Faster Go maps with Swiss Tables", The Go Blog, 26 February 2025, <https://go.dev/blog/swisstable>
- Python documentation, "Data model", method `object.__hash__`, <https://docs.python.org/3/reference/datamodel.html#object.__hash__>
- Rust documentation, standard library, `HashMap`, <https://doc.rust-lang.org/std/collections/struct.HashMap.html>
- Rust documentation, standard library, module `collections`, <https://doc.rust-lang.org/std/collections/index.html>
- Barbara Liskov: "The Power of Abstraction", slides of a talk, October 2010, <https://web.stanford.edu/class/ee380/Abstracts/110420-turing-10-slides.pdf>
- Barbara Liskov, Alan Snyder, Russell Atkinson, Craig Schaffert: "Abstraction Mechanisms in CLU", Communications of the ACM 20(8), 1977, <https://web.eecs.umich.edu/~weimerw/2008-615/reading/liskov-clu-abstraction.pdf>
