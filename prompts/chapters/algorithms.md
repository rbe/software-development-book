# Algorithms: ways to a result, and their price

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can estimate how the running time of a program grows with the data, and check the estimate by measuring.
- **Prerequisites:** chapter @data-structures. For [the last section](#ranking-the-hits-and-finding-a-word-with-a-typo), you need your folder `aimee` with the types from chapter @types. Go and Rust are needed for one comparison, and Go for one part of the exercise.
- **Why it matters:** Alone: you notice before building what will be too slow with more data. With AI: a correct result can come from a way you cannot afford.
- **Languages:** Python leads. Linear and binary search also in Go and Rust: the language changes the time of a step, the algorithm the number of steps.
- **Aimee:** before: typed modules, `search` in `aimee.py` counts the words and lists by name. After: `ranking.py` with `rank(notes, index, words)`, `distance(first, second)` and `similar(word, known_words)`; `aimee.py` has `correct(index, words)` in place of `search`.
- **People:** Edsger Dijkstra, Tony Hoare, Stephen Cook and Richard Karp, Tim Peters.
- **Security Book:** `one-password`: why a longer random password makes guessing unaffordable. In the section on big O notation.
- **Box "Tested with":** all programs ran on Ubuntu 26.04 LTS with its packages (Python 3.14.4, Go 1.26.8, Rust 1.93.1). The machine is named for the times. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Gesine looks for sheet music that a choir has bought twice. The program is quick with 1,000 titles and stands still with the 40,000 of the city library. The summary returns to it: the library had bought three titles twice on purpose.

## Outline and content
- It was fast yesterday: what an algorithm is
  `twice.py`: all pairs, or a set. Calculate the 40,000 titles in advance.
- Searching: linear and binary
  A trace on paper, the fault reported by Joshua Bloch, `bisect`, and the comparison with Go and Rust.
  - Small steps, old mistakes
  - Does another language help?
- Sorting
  Insertion sort, `sorted` with `key`, stable sorting.
- Big O notation: how the work grows
  Table and figure, reading it from the code, hidden loops, doubling the data, what it leaves out, passwords.
  - Estimate from the code
  - What the notation leaves out
  - When growth is on your side
- Divide and conquer
  Merge sort, measured beside insertion sort and `sorted`.
- Greedy algorithms: take the best now
  80 cents from stamps of 50, 40 and 10.
- Dynamic programming: never compute twice
  The same stamps, with counted calls and a map of known answers.
- Hard problems and heuristics: when nobody knows a fast way
  Round trip through eight places, factorial, P versus NP, nearest place first.
  - Good enough
- Ranking the hits, and finding a word with a typo
  TF-IDF, edit distance, and both in Aimee. A checkpoint after the rebuild: functions in order, one command, links to the finished files.
  - TF-IDF: rare words count more
  - One letter wrong
  - Into Aimee
- Exercise: the program that counts too often

## Figures
- `growth.svg`: four growth curves up to 60 items. Caption: "In the yellow corner, with five items, you cannot tell the four apart. That is where most programs are tried out."
- `merge-sort.svg`: the rows of a merge sort. Caption: "Every row moves all n values once, and there are only log n rows. That gives n log n."

## Exercise
- Part A: estimate (10 minutes)
- Part B: measure (10 minutes)
- Part C: speed it up (20 minutes)
- Part D: ask an AI (10 minutes)
- Part E: the same in Go, with a given test (20 minutes). `regulars.go` is the start, `regulars_solution.go` the solution. A map in Go has no fixed order

## Take care
- `search` still returns only notes with all words, as the query language later does. TF-IDF changes the order, not the set.
- Hoare's account names no year for Quicksort, so the chapter names none. Of Karp's paper, only the abstract could be opened; Cook's description of P versus NP counts its problems.
- Two swapped letters are two changes, so `terarce` finds nothing.
- Aimee corrects a word only if exactly one word is similar, and says so.
- Times differ between machines. The text names ours.

## New terms
algorithm (Algorithmus), binary search (Binäre Suche), sorting algorithm (Sortierverfahren), big O notation (O-Notation), time complexity (Laufzeitkomplexität), divide and conquer (Teile und herrsche), greedy algorithm (Gieriges Verfahren), dynamic programming (Dynamische Programmierung), heuristic (Heuristik)

## Sources
- Joshua Bloch: "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research Blog, 2 June 2006, <https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/>
- Python documentation, "bisect: Array bisection algorithm", <https://docs.python.org/3/library/bisect.html>
- Python documentation, "Sorting Techniques", <https://docs.python.org/3/howto/sorting.html>
- Go documentation, package `slices`, <https://pkg.go.dev/slices>
- Rust documentation, standard library, primitive type `slice`, <https://doc.rust-lang.org/std/primitive.slice.html>
- "An Interview With C.A.R. Hoare", led by Jonathan P. Bowen in 2006, edited by Len Shustek, Communications of the ACM, <https://cacm.acm.org/?p=20664>
- Tim Peters: "listsort.txt", description in the source code of Python, 2002, <https://svn.python.org/projects/python/trunk/Objects/listsort.txt>
- Edsger W. Dijkstra in an interview of 2001, printed as "An Interview With Edsger W. Dijkstra", Communications of the ACM, 2010, <https://cacm.acm.org/news/an-interview-with-edsger-w-dijkstra>
- Python documentation, "functools: Higher-order functions and operations on callable objects", <https://docs.python.org/3/library/functools.html>
- Cornell University, Computational Optimization Open Textbook, "Traveling salesman problem", <https://optimization.cbe.cornell.edu/index.php/Traveling_salesman_problem>
- Clay Mathematics Institute, "The Millennium Prize Problems", <https://www.claymath.org/millennium-problems>
- Richard M. Karp: "Reducibility Among Combinatorial Problems", in: Complexity of Computer Computations, 1972, pages 85 to 103 (we read the abstract), <https://link.springer.com/doi/10.1007/978-1-4684-2001-2_9>
- Stephen Cook: "The P versus NP Problem", description of the problem for the Clay Mathematics Institute, <https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf>
- Karen Spärck Jones: "A statistical interpretation of term specificity and its application in retrieval", Journal of Documentation 28(1), 1972, reprinted in 60(5), 2004, <https://www.staff.city.ac.uk/~sb317/idfpapers/ksj_orig.pdf>
- Python documentation, "difflib: Helpers for computing deltas", <https://docs.python.org/3/library/difflib.html>
