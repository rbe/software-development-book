# Algorithms: ways to a result, and their price

**Learning goal:** After this chapter you can estimate how the running time of a program grows with the data, and check the estimate by measuring.

**Prerequisites:** chapter @data-structures. For [the last section](#ranking-the-hits-and-finding-a-word-with-a-typo), you need your folder `aimee` with the types from chapter @types. Go and Rust are needed for one comparison, and Go for one part of the exercise.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8 and Rust 1.93.1. All times come from one machine with an Intel Xeon processor at 2.1 GHz and four processor cores, and they vary from run to run. mypy 1.19.1 finds nothing wrong in the type hints. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## It was fast yesterday: what an algorithm is

Gesine looks after the sheet music of a choir. There are 1,000 titles in the cupboard, and some were bought twice. An AI wrote a program for Gesine that lists those. It is correct, and it answers before the finger has left the Enter key.

Then the city library asks for the same favor. It has 40,000 titles. Gesine starts the program, waits, and checks whether the plug is still in the wall.

This is the heart of the program. Copy `twice.py`, `catalog.py` and the other programs of this chapter from the folder `algorithms` of the repository [software-development-examples](https://github.com/rbe/software-development-examples):

```python {file=twice.py}
def by_pairs(titles):
    twice = []
    for first in range(len(titles)):
        for second in range(first + 1, len(titles)):
            if titles[first] == titles[second]:
                twice.append(titles[first])
    return twice
```

It compares every title with every later one. That is an **algorithm**: a series of exact steps that leads from an input to a result and comes to an end. A recipe is close to one, apart from "salt to taste". The algorithm is the way, and the program is one way of writing it down. The same algorithm can be written in Python, in Go or on paper.

Several algorithms can lead to the same result. This one remembers what it has seen:

```python {file=twice.py}
def by_set(titles):
    seen = set()
    twice = []
    for title in titles:
        if title in seen:
            twice.append(title)
        seen.add(title)
    return twice
```

`catalog.py` invents catalogs of any size, and `twice.py` measures both ways with `milliseconds` from chapter @data-structures. The number of titles doubles from line to line. What will the times do?

```console {os=all}
$ python3 twice.py
1000 titles: 15.5479 0.0403 ms
2000 titles: 57.1294 0.1121 ms
4000 titles: 242.7667 0.2315 ms
```

The second column roughly doubles. The first grows about fourfold. With twice as many titles, each title has twice as many partners, and there are twice as many titles that need partners.

So what happens to Gesine? The library has 40 times as many titles, which makes 40 times 40, or 1,600 times the work. From 15.5 milliseconds, that gives 25 seconds. We measured 32 seconds for `by_pairs` and 8 milliseconds for `by_set`.

You can do this calculation before you build anything, and it saves you the evening on which a finished program turns out to be useless. When an AI brings you a program with a correct result, one question is still open: can you afford the way that led there?

## Searching: linear and binary

You are looking for a number in a list. The simple way is to begin at the front and look at every value. This is a *linear search*, and it is what `in` does with a list. With a million values, it may need a million looks.

If the list is sorted, there is a better way. Look into the middle. If the value there is too small, everything to the left of it is too small as well, and half of the list is done with. Do the same with the other half. This is **binary search**:

```python {file=search.py}
def binary(numbers, wanted):
    low = 0
    high = len(numbers)
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < wanted:
            low = middle + 1
        else:
            high = middle
    if low < len(numbers) and numbers[low] == wanted:
        return low
    return None
```

`low` and `high` mark the part that is still open. `high` itself no longer belongs to it, as with slices. Follow the program on paper with the list `[3, 8, 12, 20, 31, 45, 60, 77]` and the wanted number 45:

| `low` | `high` | `middle` | Value there | What follows |
|---|---|---|---|---|
| 0 | 8 | 4 | 31 | too small, `low` becomes 5 |
| 5 | 8 | 6 | 60 | not too small, `high` becomes 6 |
| 5 | 6 | 5 | 45 | not too small, `high` becomes 5 |

Nothing is open any more, and place 5 holds the 45. Eight values took three looks, because 8 can be halved three times until 1 is left. A million can be halved about twenty times. Twice as many values cost only one more look.

### Small steps, old mistakes

Binary search is short and easy to get wrong. If you write `low = middle`, the program never ends once a single value is left and it is too small. And if the list is not sorted, there is no error message, only a wrong answer:

```python
>>> from search import binary
>>> binary([12, 3, 45, 8], 12) is None
True
```

The 12 is there, at place 0. The program looked at 45 and then at 3, and drew conclusions that hold only for sorted lists.

Another mistake waited longer. In 2006, Joshua Bloch reported that the binary search in Java's library calculated `(low + high) / 2` with 32-bit integers. With about a billion values or more, the sum overflows and becomes negative. Bloch had written that code, and the fault had been in there for about nine years [1]. Python's integers do not overflow. In Go and Rust, we therefore write `low + (high-low)/2`.

The lesson is to take a finished one. Python has the module `bisect` [2], and `bisect_left` tells you the place where a value is or would have to be:

```python
>>> from bisect import bisect_left
>>> bisect_left([5, 12, 40, 77], 40)
2
```

### Does another language help?

`search.py`, `search.go` and `search.rs` contain the same two algorithms, and each looks for the last value of the list. This is the loop in Go:

```go {file=search.go}
	for low < high {
		middle := low + (high-low)/2
		if numbers[middle] < wanted {
			low = middle + 1
		} else {
			high = middle
		}
	}
```

In Rust, only the spelling changes:

```rust {file=search.rs}
    while low < high {
        let middle = low + (high - low) / 2;
        if numbers[middle] < wanted {
            low = middle + 1;
        } else {
            high = middle;
        }
    }
```

Run all three. `-O` asks the Rust compiler for a fast program:

```console {os="Linux, macOS"}
$ python3 search.py
$ go run search.go
$ rustc --edition 2024 -O search.rs
$ ./search
```

**Windows:** The last command is `.\search.exe`.

| Milliseconds | Python | Go | Rust |
|---|---|---|---|
| linear, 1,000 values | 0.0176 | 0.0004 | 0.0008 |
| linear, 1,000,000 values | 18.9777 | 0.6605 | 0.4929 |
| binary, 1,000 values | 0.0008 | 0.0001 | 0.0001 |
| binary, 1,000,000 values | 0.0014 | 0.0001 | 0.0001 |

With the same algorithm, Go and Rust are many times faster. But compare across the rows: at a million values, Python with binary search beats Go with linear search by a factor of more than 400. The language changes how long one step takes. The algorithm changes how many steps there are.

> **Remember:** Look for a better algorithm first, and for a faster language afterwards.

## Sorting

Binary search needs a sorted list, and people like sorted lists too. A **sorting algorithm** brings values into order. There are dozens of them, and comparing two is the classic way to get a feeling for the price of a way.

*Insertion sort* does what most people do with playing cards. Take one card after the other and put it into its place among those you already hold:

```python {file=sorting.py}
def insertion_sort(values):
    done = []
    for value in values:
        place = len(done)
        while place > 0 and done[place - 1] > value:
            place -= 1
        done.insert(place, value)
    return done
```

For each value, the inner loop walks back through half of the sorted cards on average. A loop in a loop, so expect the growth of `by_pairs`. If the list is already sorted, the inner loop stops at once, and one walk is enough. The price of an algorithm can depend on what the data looks like, and real data is often almost in order.

In your own programs, you call `sorted`, which returns a new list, or the method `sort`, which changes the list itself. With `key` you say what to sort by:

```python
>>> sorted(["pear", "fig", "kiwi", "apple"], key=len)
['fig', 'pear', 'kiwi', 'apple']
```

"pear" and "kiwi" have the same length, and they stay in the order in which they came. A sorting algorithm that promises this is *stable*, and Python's does [3]. So you can sort a list by title first and then by composer, and within each composer the titles are still in order.

Not every sort makes this promise. In Go, `slices.SortStableFunc` gives it and `slices.SortFunc` does not [4]. In Rust, `sort` is stable, while `sort_unstable` is usually faster [5]. If your program relies on the order of equal values, check which one you have.

## Big O notation: how the work grows

"Fourfold when the data doubles" is a clumsy way to talk. There is a short one. Call the number of items n, and count roughly how the steps grow with n:

- `by_set` takes one step per title: n steps.
- `by_pairs` compares n · (n − 1) / 2 pairs. For 1,000 titles, that is 499,500.

Now leave out everything that hardly matters when n is large. The half stays a half, whatever n is, and the −1 disappears beside a million. What remains is n². We write O(n²) and say "O of n squared". This is **big O notation**: it names how the steps grow at most when the amount of data grows, without constant factors and smaller parts. How the running time depends on the size of the input is called the **time complexity** of an algorithm.

| Notation | Example | Steps at n = 1,000 | At n = 1,000,000 | Twice the data |
|---|---|---|---|---|
| O(1) | look up a key in a map | 1 | 1 | the same time |
| O(log n) | binary search | 10 | 20 | one step more |
| O(n) | walk through a list | 1,000 | a million | double |
| O(n log n) | good sorting | 10,000 | 20 million | a little more than double |
| O(n²) | compare all pairs | a million | a trillion | four times |

log n, the *logarithm*, is the number of times you can halve n until 1 is left. The line for the map holds on average, as long as its buckets stay short.

![Four curves for 1 to 60 items. The curve for n squared leaves the picture at 24 items. The curve for n log n climbs to 354 steps, the one for n to 60, and the one for log n stays below 6. In a small yellow corner on the left, all four lie together.](../images/growth.svg)
*Figure: In the yellow corner, with five items, you cannot tell the four apart. That is where most programs are tried out.*

### Estimate from the code

You can often read the growth from the source code:

1. One walk through the data: O(n).
2. A walk inside a walk: O(n²).
3. Halving in each round: O(log n).
4. Parts one after the other: only the worst one counts. Sort, then walk through: O(n log n).

The second rule has a trap, because the inner walk may hide in a harmless word. For a list, `in`, `count`, `index` and `insert(0, ...)` all walk. One line in a loop, and the program is quadratic.

Then check the estimate: measure, double the data, measure again. If the time doubles, the growth is about linear. If it becomes four times as long, it is n². This takes two minutes and also works with programs whose source code you do not understand.

### What the notation leaves out

Big O does not tell you the time. The constant factor it drops was the whole difference between Python and Go in the table above. With ten values, an O(n²) algorithm may well be the fastest, because its steps are simple.

It also matters which case is meant. Insertion sort takes O(n) steps for a sorted list and O(n²) for one in reverse order. If nobody says which, ask about the worst case, above all for a service that strangers can send data to.

And time is not the only price. `by_set` needs memory for up to n titles, while `by_pairs` needs next to none. You buy time with memory here, which is usually a good deal.

### When growth is on your side

There is a worse line than n². With 2ⁿ, *one* more item doubles the work. Passwords live on this. Somebody who tries out all passwords of random small letters has 26 times as much work with every further letter. Suppose they manage a billion attempts per second:

| Random letters | Time for all of them |
|---|---|
| 8 | 3.5 minutes |
| 12 | 3 years |
| 16 | 1.4 million years |

A computer that is ten times as fast does not even make up for one letter. This holds only for passwords drawn at random. Words and dates are guessed first, and a stolen password is not guessed at all. The chapter ["One Password for Everything"](https://github.com/rbe/security-book/blob/main/chapters/one-password/content/one-password.md) of the Security Book says what to do instead.

## Divide and conquer

How does good sorting get by with n log n steps? With an idea that you will recognize in many algorithms. **Divide and conquer** splits a task into smaller ones of the same kind, solves those, and puts the results together.

Two lists that are already sorted are easy to join. The smallest value of all is at the front of one of them, so compare only the two front values, take the smaller one, and repeat:

```python {file=sorting.py}
def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    return result + left[i:] + right[j:]
```

When one list is used up, the rest of the other follows as it is. With equal values, the left one goes first, and that makes the sort stable.

Where do sorted lists come from? From sorting the halves in the same way. A list with one value is sorted, and there the recursion ends:

```python {file=sorting.py}
def merge_sort(values):
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    return merge(merge_sort(values[:middle]), merge_sort(values[middle:]))
```

![Eight single values in the top row are merged into four sorted pairs, these into two sorted lists of four, and these into one sorted list of eight. Beside each of the three lower rows it says: 8 values merged.](../images/merge-sort.svg)
*Figure: Every row moves all n values once, and there are only log n rows. That gives n log n.*

`sorting.py` compares the two with Python's own. It checks first that all three give the same result. These are the times in milliseconds:

| Titles | `insertion_sort` | `merge_sort` | `sorted` |
|---|---|---|---|
| 1,000 | 10.9681 | 1.1213 | 0.1086 |
| 2,000 | 44.5299 | 2.3794 | 0.2538 |
| 4,000 | 180.1091 | 5.2278 | 0.5777 |
| 8,000 | 723.3046 | 11.4591 | 1.2872 |

Read the columns downwards. The first grows fourfold, the second a little more than twofold. The third grows like the second and is about nine times faster, because it is written in C and makes use of parts that are already in order.

Two names belong to this section. Tony Hoare met the problem as a visiting student in Moscow, through a project for translating Russian: the words of a sentence had to be in order before a program could look them up on a magnetic tape. The first idea was a slow one, today called bubble sort. The second was *Quicksort*: choose one value, put everything smaller to its left and everything larger to its right, and do the same with both sides [6]. It divides before the work, where merge sort joins after it. And Tim Peters wrote the sort that Python has used since 2002, a merge sort that first looks for stretches which are in order already. Peters called it, "modestly", *timsort*, and credited it with "supernatural performance" on data that is partly sorted [7]. Real lists often are.

So here too, take the finished one. You write a merge sort to understand it. For your program, you want the sort that thousands of others have already tested for you.

## Greedy algorithms: take the best now

A letter costs 80 cents, and in the drawer are stamps of 50, 40 and 10 cents. You want to stick on as few as possible. The obvious way: take the largest stamp that fits, then the largest that fits into the rest.

```python {file=stamps.py}
def greedy(amount):
    used = []
    for stamp in STAMPS:
        while stamp <= amount:
            used.append(stamp)
            amount -= stamp
    return used
```

A **greedy algorithm** takes what looks best at each step and never takes a decision back. That makes it short and fast. Try it with 80 before you read on, first in your head:

```python
>>> from stamps import greedy
>>> greedy(80)
[50, 10, 10, 10]
```

Four stamps. Two of 40 would have done it. The 50 looked best and spoiled the rest.

With euro coins, the same algorithm always finds the fewest coins. Whether being greedy pays off depends on the task, and one example that works proves nothing. A greedy solution from an AI is short and looks convincing, so test it: write a slow program that tries out everything, and compare the two for many small inputs. Slow does not matter there.

There are tasks for which being greedy is provably right. The most famous belongs to Edsger Dijkstra: find the shortest way through a net of roads of different lengths. Always go on from the place that is nearest to the start so far and is not finished yet. Since no road has a negative length, no detour can make this place nearer later, and so the decision never has to be taken back. Dijkstra thought it out in 1956 on the terrace of a café in Amsterdam, in twenty minutes and without pencil and paper, and later believed that this was the reason why it became so simple [8]. A route planner still builds on this idea.

## Dynamic programming: never compute twice

Here is that slow program. The last stamp on the letter is a 50, a 40 or a 10. So try each of them, find the fewest stamps for what is left, and take the best of the three:

```python {file=stamps.py}
def fewest(amount):
    global calls
    calls += 1
    if amount == 0:
        return 0
    return 1 + min(fewest(amount - stamp) for stamp in STAMPS if stamp <= amount)
```

`calls` only counts how often the function is called, and `global` lets it change the variable outside. In the brackets of `min` stands a loop in its short form, as you know it from chapter @functions-and-lists. The last line goes through all stamps that are not too large, calls the function for what each of them leaves, and `min` takes the smallest answer. The amount must be a multiple of 10, or `min` has nothing to choose from.

The result is right. The price is terrible, because the function solves the same tasks again and again. It gets to 30 cents by 50, by 40 and 10, by 10 and 40, by five times 10, and every time it starts from zero. A piece of paper helps:

```python {file=stamps.py}
def fewest_known(amount, known):
    if amount == 0:
        return 0
    if amount not in known:
        rests = [amount - stamp for stamp in STAMPS if stamp <= amount]
        known[amount] = 1 + min(fewest_known(rest, known) for rest in rests)
    return known[amount]
```

`known` is a map from each amount to its answer. Predict how many entries it will have for 320 cents.

```console {os=all}
$ python3 stamps.py
greedy: [50, 10, 10, 10]
80: 2 stamps, 35 calls, 8 amounts remembered
160: 4 stamps, 901 calls, 16 amounts remembered
240: 5 stamps, 22727 calls, 24 amounts remembered
320: 7 stamps, 573577 calls, 32 amounts remembered
```

Each 80 cents more multiply the calls by 25, while the memory gets eight more entries. **Dynamic programming** solves a large task from the answers to smaller ones, and computes and stores each of them only once. The name is misleading, since nothing about it is particularly dynamic.

It helps when the same small tasks return. In merge sort they do not, because every half is a different list, so remembering gains nothing there. If you want the memory without writing it yourself, Python has `functools.cache`, one line above a function [9]. It never forgets anything, so do not put it above a function that is called with ever new values in a program that keeps running.

## Hard problems and heuristics: when nobody knows a fast way

The choir is giving a concert, and Gesine wants to bring flyers to eight places, starting at the church and ending there. Which round trip is the shortest?

`tour.py` can try every order. The first stop is one of eight, the next one of the remaining seven, and so on: 8 · 7 · 6 · 5 · 4 · 3 · 2 · 1 = 40,320 orders. This product is called the *factorial* of 8, written 8!. Each order took our machine not quite two millionths of a second. Continue the calculation:

| Places to visit | Orders | Time to try them all |
|---|---|---|
| 8 | 40,320 | 0.07 seconds, measured |
| 10 | 3.6 million | 7 seconds |
| 15 | 1.3 trillion | 27 days |
| 20 | 2.4 quintillion | about 140,000 years |

No faster computer helps against that. There are cleverer ways than trying everything, and they get much further. But nobody knows an algorithm that finds the shortest trip for *every* map and whose steps do not explode in this way. The task has a name, the *traveling salesman problem* [10]. Timetables, packing a truck and cutting parts from a sheet of metal are often of the same kind.

Behind them is the most famous open question of computer science, *P versus NP*: if a solution is easy to check, is it also easy to find? Whoever answers it gets a million dollars from the Clay Mathematics Institute [11]. So far, nobody has. In practice, one thing counts: if your task is of this kind, neither you nor an AI will come up with the fast and always perfect solution this afternoon. Be suspicious if somebody claims to have it.

How do you know that a task is of this kind? In 1971, Stephen Cook proved it for a first one from logic. A year later, Richard Karp showed that twenty more tasks, about packing, routes and timetables for example, are just as hard as the first [12][13]. The question whether a round trip exists that touches each point of a net exactly once is of this kind too. Whoever finds a fast way for one of these tasks has found it for all of them. They are called *NP-complete*, and the word is worth knowing, because it ends the search for a perfect solution and starts the one for a good solution.

### Good enough

What you can have is a **heuristic**: a rule that usually gives a good result quickly and does not promise the best one. For the flyers: always go to the nearest place that is still missing.

```python {file=tour.py}
def nearest(start):
    tour = [start]
    left = set(PLACES) - {start}
    while left:
        # sorted: of two places equally near, always take the same one.
        here = PLACES[tour[-1]]
        following = min(sorted(left), key=lambda place: dist(here, PLACES[place]))
        tour.append(following)
        left.remove(following)
    return tour
```

`lambda place: ...` is a small function without a name: it gets a place and returns its distance from the last stop. `dist` comes from the module `math`. This is a greedy algorithm again, so you know what to expect:

```console {os=all}
$ python3 tour.py
nearest: 37.5 in 0.075 ms
  church, bakery, town hall, school, cinema, library, pharmacy, museum, station
shortest: 30.0 in 70.756 ms
  church, bakery, town hall, school, station, museum, cinema, library, pharmacy
orders tried: 40320
```

The quick trip is a quarter longer than the best one. For a walk with flyers, that is annoying. For 200 parcels every day, it is money, and then a better heuristic is worth the effort.

> **Careful:** A heuristic does not tell you how far it is from the best result. Compare it with the exact solution for small cases, as we did here, and write in the documentation that it is one.

You can often also change the task. Perhaps the flyers can be split between two people, and then there are two short trips with four places each. That is 24 orders per person.

## Ranking the hits, and finding a word with a typo

Aimee finds notes, but it lists them by date. Ask for "the terrace" in the collection, and three notes contain both words. Which one should come first?

The simplest score counts how often the words occur. That is what the function `search` in your `aimee.py` puts into a `Hit`. Then the note about the café on the roof wins, with five: "terrace" once and "the" four times. It wins because of a word that says nothing, for "the" is in 34 of the 40 notes. "terrace" is in three.

### TF-IDF: rare words count more

In 1972, Karen Spärck Jones suggested giving a match on a rare word more weight than one on a frequent word, and showed with three collections of documents that searches got better [14]. A common form of this today is *TF-IDF*, short for "term frequency, inverse document frequency". It multiplies two numbers for each word:

- the share of the word in this note: how often it occurs, divided by the number of words
- its rarity: the logarithm of the number of all notes divided by the number of notes with the word

The logarithm sees to it that a word that is ten times rarer does not count ten times as much. A word that is in all notes gets log 1, which is 0. Which base it has makes no difference to the order. Python's `log` uses the natural one.

Make a new module, `ranking.py`:

```python {file=ranking.py}
def rank(notes: dict[str, str], index: dict[str, set[str]], words: list[str]) -> list[Hit]:
    hits = []
    for name in lookup(index, words):
        found = split(notes[name])
        score = 0.0
        for word in words:
            # How much of this note is the word, and how rare is it in all notes?
            share = found.count(word) / len(found)
            rarity = log(len(notes) / len(index[word]))
            score += share * rarity
        hits.append(Hit(source=name, score=score, excerpt=title_of(notes[name])))
    # Highest score first. Equal scores: by name, so that the order is always the same.
    return sorted(hits, key=lambda hit: (-hit.score, hit.source))
```

The index pays off twice here: it finds the notes, and the size of each set says how rare the word is. Only the notes that were found are split. At the end, `sorted` compares pairs: first the score with a minus in front, so that the highest comes first, then the name.

At the top of the file stand the imports:

```python {file=ranking.py}
from math import log

from index import lookup
from model import Hit
from notes import title_of
from text import split
```

These are the scores for "the terrace":

| Note | "the" | "terrace" | Words | Counted | TF-IDF |
|---|---|---|---|---|---|
| Terrace boards | 2 | 2 | 21 | 4 | 0.262 |
| Terrace in winter | 1 | 2 | 21 | 3 | 0.254 |
| Café on the roof | 4 | 1 | 24 | 5 | 0.135 |

The café has moved from the first place to the last. Check one line with a calculator: 2/21 · log(40/34) + 2/21 · log(40/3).

TF-IDF is a heuristic too. It knows nothing about what you meant, and it prefers short notes, because one word has a larger share in them. Whether an order is good can only be judged with questions whose answers you know. The collection has some in `questions.tsv`, and chapter @first-tests will use them.

### One letter wrong

You type `search terace`, and Aimee finds nothing. It could look for words that are almost the same. The *edit distance* of two words is the smallest number of changes that turns one into the other, where a change inserts, removes or replaces one letter. From "terace" to "terrace", it is 1.

To calculate it, look at the beginnings of the two words. Suppose you know the distances for all shorter beginnings. Then the last step was one of three: a letter replaced (free if the two are equal), removed or inserted. Take the cheapest. That is the pattern of the stamps, and this time the paper is a table that is filled row by row:

```python {file=ranking.py}
def distance(first: str, second: str) -> int:
    # row[j]: changes from the part of first read so far to the first j letters of second
    row = list(range(len(second) + 1))
    for i, letter in enumerate(first, start=1):
        above = row
        row = [i]
        for j, other in enumerate(second, start=1):
            replaced = above[j - 1]
            if letter != other:
                replaced += 1
            row.append(min(replaced, above[j] + 1, row[j - 1] + 1))
    return row[-1]
```

Only the row above is ever needed, so the program keeps just two rows. One comparison takes as many steps as the product of the two lengths. For words, that is little. For all words of the notes it adds up, so `similar` asks a cheap question first:

```python {file=ranking.py}
def similar(word: str, known_words: list[str]) -> list[str]:
    close = []
    for known in known_words:
        # The lengths are compared first, because that costs almost nothing.
        if abs(len(known) - len(word)) <= 1 and distance(word, known) == 1:
            close.append(known)
    return sorted(close)
```

If the lengths differ by two, one change cannot be enough. This shortcut is exact, unlike a heuristic. Python also has a finished tool for the purpose, `difflib.get_close_matches` [15]. It uses another measure of similarity, and we want a rule that can be explained in one sentence.

### Into Aimee

In `aimee.py`, the function `correct` replaces `search`:

```python {file=aimee.py}
def correct(index: dict[str, set[str]], words: list[str]) -> list[str]:
    corrected = []
    for word in words:
        if word not in index:
            close = similar(word, list(index))
            if len(close) == 1:
                print(f'No note has "{word}". Searching for "{close[0]}".')
                word = close[0]
            elif len(close) > 1:
                print(f'No note has "{word}". Similar words:', ", ".join(close))
        corrected.append(word)
    return corrected
```

`list(index)` gives the keys of the map, which are all known words. If exactly one is similar, Aimee takes it and says so. If there are several, it does not guess. In the case `["search", *words]`, two lines take the place of the call of `search`:

```python {file=aimee.py}
            index = build(notes)
            hits = rank(notes, index, correct(index, wanted))
```

Import `rank` and `similar` from `ranking`, and remove `lookup`, `Hit` and `title_of` from the imports, because `aimee.py` no longer uses them.

```console {os=all}
$ python3 aimee.py --notes collection search the terrace
2026-05-23-terrace-boards.txt: Terrace boards
2026-01-25-winter-terrace.txt: Terrace in winter
2026-06-11-roof-cafe.txt: Café on the roof
Found: 3
$ python3 aimee.py --notes collection search terace
No note has "terace". Searching for "terrace".
2026-01-25-winter-terrace.txt: Terrace in winter
2026-05-23-terrace-boards.txt: Terrace boards
2026-06-11-roof-cafe.txt: Café on the roof
Found: 3
$ python3 aimee.py --notes collection search cat
No note has "cat". Similar words: at, can, car, cut, eat, sat
Found: 0
```

In the second search, the first two notes have the same score, so the name decides. The third one shows why Aimee asks back: with short words, one letter changes everything. And here is a counter-check that ought to fail: `search terarce`, with two letters swapped, finds nothing, because swapping counts as two changes.

**Checkpoint.** You have changed `aimee.py` in several places, so compare. Its functions now stand in this order: `read_notes`, `add_note`, `count_words`, `line_for`, `correct`, `run`, `main`. In `ranking.py` they are `rank`, `distance` and `similar`. One command runs through all the new ones:

```console {os=all}
$ python3 aimee.py --notes collection search café terace
No note has "terace". Searching for "terrace".
2026-06-11-roof-cafe.txt: Café on the roof
Found: 1
```

If yours says something else, lay it beside the finished files, [aimee.py](https://github.com/rbe/software-development-examples/blob/main/algorithms/aimee.py) and [ranking.py](https://github.com/rbe/software-development-examples/blob/main/algorithms/ranking.py).

## Exercise: the program that counts too often

Gesine's choir writes a list at the door: one name per visit. Everybody who has come to at least three concerts gets a free ticket. `regulars.py` finds these people, correctly and slowly:

```python {file=regulars.py}
def regulars(visits):
    names = []
    for name in visits:
        if visits.count(name) >= 3 and name not in names:
            names.append(name)
    return names
```

`make_visits(number)` in the same file invents a list of visits.

### Part A: estimate (10 minutes)

Only one `for` is to be seen. How does the time grow with the number of visits? Write down the big O and the reason. With 1,000 visits, our machine took 10 milliseconds. Estimate 2,000, 4,000 and 40,000.

### Part B: measure (10 minutes)

Measure 1,000, 2,000 and 4,000 with `milliseconds`. Was your growth right?

### Part C: speed it up (20 minutes)

Write `regulars_fast(visits)` with the same result in the same order. Before you measure, compare the two with `assert`. How large is the gain at 4,000 visits, and what would it be at 40,000?

### Part D: ask an AI (10 minutes)

Give `regulars` to an AI and ask for a faster version and its big O. Check the claim without asking the AI again.

### Part E: the same in Go (20 minutes)

Write the fast version once more, in Go. `regulars.go` has the signature of `regularsFast` and returns nothing useful yet, and `regulars_test.go` has the test. It expects the names in the order of their first visit:

```console {os=all}
$ go test regulars.go regulars_test.go
--- FAIL: TestRegularsFast (0.00s)
...
```

Can you translate your Python line by line? Try it, and read what the test says.

<details>
<summary>Hints for the solution</summary>

**Part A.** `visits.count(name)` walks through the whole list, and it does so for every visit. That is O(n²). `name not in names` is another hidden walk, through a shorter list. Expect 40, 160 and 16,000 milliseconds.

**Part C.** Count once, then choose:

```python {file=regulars_fast.py}
def regulars_fast(visits):
    counts = {}
    for name in visits:
        counts[name] = counts.get(name, 0) + 1
    return [name for name in counts if counts[name] >= 3]
```

The last line builds a list from all names with at least three visits. A map in Python keeps the order in which the keys came in, so the order is the same as before. Our times:

```console {os=all}
$ python3 regulars_fast.py
1000 visits: 10.4510 0.0831 ms
2000 visits: 49.9638 0.1744 ms
4000 visits: 176.0271 0.3497 ms
```

At 4,000 visits, the new one is about 500 times faster. At 40,000, the slow one takes a hundred times as long and the fast one ten times, so the gain is ten times larger again: about 5,000. The gain is not a fixed number. It grows with the data.

**Part D.** Use the same `assert` with lists of several sizes, an empty one included, then double the data and measure. A version that sorts first is right as well, with O(n log n), but it gives the names in another order.

**Part E.** Counting is even shorter than in Python: `counts[name]++`. But a walk through a map has no fixed order in Go, so the last line of the Python version cannot be translated. The names need a list of their own:

```go {file=regulars_solution.go}
	counts := map[string]int{}
	var names []string
	for _, name := range visits {
		counts[name]++
		if counts[name] == 1 {
			names = append(names, name)
		}
	}
```

A second loop goes through `names` and keeps those with three visits or more. The complete function is in `regulars_solution.go`. It is still O(n): two walks, one after the other.

</details>

### How to check your solution

- Beside every measured time stands an estimate that you wrote down earlier.
- From 1,000 to 4,000 visits, the old version gets about 16 times slower and the new one about 4 times.
- Counter-check: change `>= 3` to `> 3` in the new version. The `assert` must stop the program. If it does not, it compares nothing.
- `go test regulars.go regulars_test.go` begins with `ok`. The test calls your function twenty times for each case, because a wrong order can be right by chance.

## Summary

- An algorithm is a series of exact steps to a result. Different ways to the same result can cost milliseconds or years.
- Big O notation says how the steps grow with the data. Read it from the loops, including the hidden ones, and check it by doubling the data.
- Binary search halves a sorted list in each step. Good sorting takes n log n steps, and you use the one from the standard library.
- Divide and conquer splits a task, dynamic programming remembers answers that are needed again. A greedy algorithm never looks back, and you have to test whether it may.
- For some tasks, nobody knows a fast exact way. A heuristic gives a good result without a promise.
- Aimee now sorts its hits by TF-IDF and forgives one wrong letter.

Gesine's program now needs 8 milliseconds for the 40,000 titles of the library. It found three that had been bought twice. The library knew. They are for the people who write in the margins.

### Review questions

1. A program takes 2 seconds for 10,000 records and 8 seconds for 20,000. What do you expect for 100,000?
2. Why may you not use binary search for the notes as they come, sorted by date, when you are looking for a title?
3. You need to look for one single value in an unsorted list. Is it worth sorting it first?
4. An AI gives you a program with a greedy algorithm and one example that works. What do you do?
5. When does remembering results not speed up a recursive function?
6. What does TF-IDF do with a word that is in every note?

<details>
<summary>Answers</summary>

1. Double the data, four times the time: that looks like O(n²). Ten times the data of the first run means a hundred times the time, about 200 seconds.
2. The list is sorted by something else. Half of it can be ruled out only if the order is that of the wanted value.
3. No. Sorting costs n log n steps, looking at every value only n. It pays off if you search many times.
4. Write a slow version that tries out everything, and compare the two with many small inputs.
5. When it never gets the same input twice, as in merge sort.
6. Its rarity is log 1, which is 0, so it does not count at all.

</details>

### New terms

algorithm, binary search, sorting algorithm, big O notation, time complexity, divide and conquer, greedy algorithm, dynamic programming, heuristic. Short explanations are in the glossary (chapter @glossary).

### What comes next

So far, the price of an algorithm was time. The next one is paid in bytes. Chapter @information asks how short a message can become without losing anything, meets a greedy algorithm that is provably right, and then makes the message a little longer again, so that it repairs itself.

## Sources {-}

1. Joshua Bloch: "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research Blog, 2 June 2006, <https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/>
2. Python documentation, "bisect: Array bisection algorithm", <https://docs.python.org/3/library/bisect.html>
3. Python documentation, "Sorting Techniques", <https://docs.python.org/3/howto/sorting.html>
4. Go documentation, package `slices`, <https://pkg.go.dev/slices>
5. Rust documentation, standard library, primitive type `slice`, <https://doc.rust-lang.org/std/primitive.slice.html>
6. "An Interview With C.A.R. Hoare", led by Jonathan P. Bowen in 2006, edited by Len Shustek, Communications of the ACM, <https://cacm.acm.org/?p=20664>
7. Tim Peters: "listsort.txt", description in the source code of Python, 2002, <https://svn.python.org/projects/python/trunk/Objects/listsort.txt>
8. Edsger W. Dijkstra in an interview of 2001, printed as "An Interview With Edsger W. Dijkstra", Communications of the ACM, 2010, <https://cacm.acm.org/news/an-interview-with-edsger-w-dijkstra>
9. Python documentation, "functools: Higher-order functions and operations on callable objects", <https://docs.python.org/3/library/functools.html>
10. Cornell University, Computational Optimization Open Textbook, "Traveling salesman problem", <https://optimization.cbe.cornell.edu/index.php/Traveling_salesman_problem>
11. Clay Mathematics Institute, "The Millennium Prize Problems", <https://www.claymath.org/millennium-problems>
12. Richard M. Karp: "Reducibility Among Combinatorial Problems", in: Complexity of Computer Computations, 1972, pages 85 to 103 (we read the abstract), <https://link.springer.com/doi/10.1007/978-1-4684-2001-2_9>
13. Stephen Cook: "The P versus NP Problem", description of the problem for the Clay Mathematics Institute, <https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf>
14. Karen Spärck Jones: "A statistical interpretation of term specificity and its application in retrieval", Journal of Documentation 28(1), 1972, reprinted in 60(5), 2004, <https://www.staff.city.ac.uk/~sb317/idfpapers/ksj_orig.pdf>
15. Python documentation, "difflib: Helpers for computing deltas", <https://docs.python.org/3/library/difflib.html>

Gesine, the choir, the library with its 40,000 titles, the drawer with the stamps and all notes are invented.
