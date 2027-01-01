# Data structures: arrays, lists, hash tables, trees, graphs

**Learning goal:** After this chapter you can choose a fitting data structure for a task and justify the choice with a measurement.

**Prerequisites:** chapter @memory. You need your folder `aimee` with the state of chapter @files-and-errors and the folder `collection` in it. Go and Rust are needed only in the sections on [records](#records-and-structs-fields-that-belong-together) and [arrays](#arrays-and-dynamic-lists), and Go for one part of the exercise.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8 and Rust 1.93.1. All times come from one machine with an Intel Xeon processor at 2.1 GHz and four processor cores. Yours will differ, but the proportions should be similar. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## Ten thousand notes: when a list gets slow

Aunt Ottilie has written one page about her garden every evening since 1 May 1999. That makes ten thousand pages, and her niece has typed them all in. You are proud of Aimee, so you offer to help. "Then ask it when we had hail", says Aunt Ottilie.

Her diary is not in this book, but `many.py` makes one of the same size. Copy `many.py`, `measure.py` and `slow.py` from the folder `data-structures` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into `aimee`. `make_notes(number)` returns a map from file names to texts, as `read_folder` does. Each text has 200 garden words drawn at random, and the word "hail" stands in exactly three of them.

A claim that something is slow needs a number. This function measures any other function:

```python {file=measure.py}
def milliseconds(function, *inputs):
    times = []
    for _ in range(5):
        start = perf_counter()
        function(*inputs)
        times.append((perf_counter() - start) * 1000)
    return f"{sorted(times)[2]:.4f}"
```

You hand over the function without brackets, so it is not called yet. `*inputs` collects whatever it needs. `perf_counter` is a clock for short times. The computer does other things on the side, so one run says little. We take five and use the middle one.

`slow.py` contains the `find` from chapter @files-and-errors and measures it with 100, 1,000 and 10,000 notes. If 100 notes take about 6 milliseconds, what do you expect for the other two?

```console {os=all}
$ python3 slow.py
100 notes: 5.6610 ms
1000 notes: 61.8486 ms
10000 notes: 572.7913 ms
```

Ten times the notes, ten times the time. `find` splits every note into words and compares them one by one, two million words to find three. Half a second is bearable for one person with one question. It is less so if ten people ask at once, or if the diary is that of a whole town.

A faster computer would make all three numbers smaller. The growth would stay. To change the growth, you have to arrange the data in another way, and a way of arranging data is called a **data structure**. This decision saves more work than polishing a loop ever will. An AI takes it for you without asking, usually in favor of a list, and only somebody who knows the others can object.

## Records and structs: fields that belong together

Begin small. A note has a name, a title and a number of words. You could keep three lists, and then sort one of them. From that moment on, every note has somebody else's title.

What belongs together should be stored together. A **record** is a value made of a fixed number of fields, each with a name. Python has several ways to write one. The shortest is `namedtuple`:

```python
>>> from collections import namedtuple
>>> Note = namedtuple("Note", ["name", "title", "words"])
>>> note = Note("2026-08-30-bins.txt", "Bins", 10)
>>> note.title
'Bins'
>>> note.titel
Traceback (most recent call last):
  ...
AttributeError: 'Note' object has no attribute 'titel'. Did you mean: 'title'?
```

A map with the keys `"name"` and `"title"` would do the job too, but it accepts any key: `note["titel"] = "Bins"` adds a fourth field without a word. A record has a fixed shape. Take a map when the keys are data, such as words or names of people. Take a record when you know the fields while you are writing the program.

In Go and Rust, as in C, the record is part of the language and is called a **struct**:

```go {file=fields.go}
type Note struct {
	Name  string
	Title string
	Words int
}
```

You read a field with `note.Title`, and a misspelled field stops the compiler. In memory, the fields lie one behind the other, as you saw when a long word ran into its neighbor `count`. More about giving values a shape follows in chapter @types.

## Arrays and dynamic lists

An **array** is a row of values of the same size that lie directly behind each other in memory. That makes one thing very cheap: the address of value number 5,000 is the start plus 5,000 times the size. The computer calculates it and goes there. It does not matter how long the row is.

The price is that the row has no gaps. An array has a fixed length, and to put something in at the front, all others have to move.

What you know as a list in Python, `Vec` in Rust or slice in Go is an array that can grow. When it is full, the program takes a larger piece of memory and moves the contents there. Python reserves some extra places each time, so that this rarely happens [1]. You can watch it. `getsizeof` says how many bytes a list takes up:

```python
>>> import sys
>>> beds = []
>>> for number in range(10):
...     beds.append(number)
...     print(len(beds), sys.getsizeof(beds))
...
1 88
2 88
3 88
4 88
5 120
6 120
7 120
8 120
9 184
10 184
```

(After the last line of the loop, press Enter once more.) Ten times `append`, and only three times did the size change.

`lists.py` does four things a thousand times each, with a small and with a large list. Which ones will get slower? Write it down before you look:

| 1,000 times, in milliseconds | 1,000 values | 100,000 values |
|---|---|---|
| read the value in the middle | 0.04 | 0.04 |
| add at the end and remove it again | 0.02 | 0.03 |
| add at the front and remove it again | 0.28 | 39.94 |
| the same at the front of a `deque` | 0.03 | 0.03 |

Only the third line depends on the length. `insert(0, value)` pushes all 100,000 values one place on, and `pop(0)` pulls them back. The fourth line belongs to a structure that comes in a moment.

### Beyond the end

A list with three values has the places 0, 1 and 2. What happens at place 3? This Go program counts from 1, as people do:

```go {file=bounds.go}
	beds := []string{"beans", "peas", "roses"}
	for number := 1; number <= len(beds); number++ {
		fmt.Println(beds[number])
	}
```

```console {os=all}
$ go run bounds.go
peas
roses
panic: runtime error: index out of range [3] with length 3
...
```

It has two faults. The loud one is at the end. The quiet one is at the beginning: the beans are missing, and nobody complains. In Rust, `beds[number]` would stop in the same way. But Rust also offers `get`, which returns the `Some` or `None` that you know from its maps:

```rust {file=bounds.rs}
        match beds.get(number) {
            Some(bed) => println!("{bed}"),
            None => println!("There is no bed {number}."),
        }
```

Now the missing place is an answer and not an accident. All four languages side by side:

| | Place 3 of 3 | Place -1 |
|---|---|---|
| C | reads or damages whatever lies there | the same, in front of the array |
| Python | `IndexError` | the last value |
| Go | stops with a panic | stops with a panic, or does not compile |
| Rust | stops with a panic, or `None` with `get` | does not compile |

Python's -1 is handy when you mean it. If a calculation gives -1 by mistake, you get a wrong value without a message. The best protection is not to calculate places at all: `for bed in beds` cannot miss.

## Linked lists

If moving everything is the problem, give up the row. In a **linked list**, every value sits in a small package of its own, a *node*, together with a reference to the next node. The nodes may lie anywhere in memory. In Python, a pair is enough to show it:

```python {file=chain.py}
def show(node):
    while node is not None:
        value, node = node
        print(value)


beds = ("beans", ("peas", ("roses", None)))
more = ("tulips", beds)
show(more)
print(more[1] is beds)
```

`value, node = node` takes the pair apart: the value, and the next node. Then the loop goes on from there, until `None` says that nothing follows. Predict the five lines of output, the last one in particular.

```console {os=all}
$ python3 chain.py
tulips
beans
peas
roses
True
```

The tulips got to the front without moving anything. The new node leads to the old list, and the old list does not notice. `True` says that both really share the same nodes.

The bill comes when you ask for value number 5,000. There is no address to calculate. You have to start at the front and follow 5,000 references. Each node also needs room for its reference, and the processor has to fetch its data from all over the memory. That is why Rust's own documentation says of its `LinkedList` that a `Vec` or a `VecDeque` is almost always the better choice [2].

So you will rarely write one yourself. You should still recognize the idea, because it returns in everything that is built of nodes and references: in the trees below, and in the history of Git, where each version leads to the one before it.

## Stacks and queues

Sometimes the structure is less about where the values lie than about who comes next. There are two simple rules.

A **stack** hands out the value that was put in last. You know the call stack. The "undo" of an editor is another one: the last change is taken back first. In Python, a list does it with `append` and `pop()`, both at the cheap end.

A **queue** hands out the value that has been waiting longest. Print jobs wait in one, and so do customers at a bakery, in most countries. With a list you would have to take from the front, and you have just seen what that costs. For this there is `deque`, short for "double-ended queue", which is fast at both ends but slow in the middle when it is long [3]:

```python
>>> from collections import deque
>>> jobs = deque(["water", "weed"])
>>> jobs.append("mow")
>>> jobs.popleft()
'water'
>>> undo = ["water", "weed"]
>>> undo.append("mow")
>>> undo.pop()
'mow'
```

The same three values, and a different one comes out. A program that uses a queue where a stack belongs does all of its work in the wrong order and reports no error.

> **Careful:** A queue that is filled faster than it is emptied grows until the memory is full. Decide in advance what happens when it gets too long: refuse new jobs, or throw old ones away.

### First the smallest: the heap

Often neither the newest nor the oldest is next, but the most urgent. A **priority queue** hands out the smallest value first, in whatever order the values came in. Python has one in the module `heapq` [4]:

```python
>>> import heapq
>>> jobs = [(3, "mow"), (1, "water"), (2, "weed")]
>>> heapq.heapify(jobs)
>>> heapq.heappush(jobs, (0, "catch the goat"))
>>> heapq.heappop(jobs)
(0, 'catch the goat')
>>> heapq.heappop(jobs)
(1, 'water')
```

Pairs are compared by their first part, so the number is the urgency. `heapify` arranges the list as a *heap*, a structure in which only one thing is sure: the smallest value is at the front. The rest is in half-order, and that makes it cheap. With a million jobs, `heappush` and `heappop` need about twenty steps, where a sorted list would have to move up to a million values. (The memory area from chapter @memory has the same name and nothing else in common with it.)

The same trick finds the ten best of many hits without sorting them all. Keep ten in a heap. The weakest of them is at the front, and every better hit pushes it out:

```python
>>> heapq.nlargest(2, [5, 12, 3, 40, 7])
[40, 12]
```

The price is the half-order: whoever looks for another value than the smallest has to walk through everything.

## Hash tables: what is inside a map

A map finds a value by its key, and in chapter @functions-and-lists that was a tool that works. Now open it. The idea goes back to Hans Peter Luhn, who suggested in 1953, in a memo at IBM, that a search gets faster if you put the items into "buckets" [5].

An array finds a place at once if you know its number. So make a number out of the key. A **hash table** is an array of buckets, and a *hash function* calculates from each key the bucket in which it belongs. Ours is as simple as possible. It adds up the numbers of the characters:

```python {file=buckets.py}
def number_of(key):
    total = 0
    for char in key:
        total += ord(char)
    return total
```

"hail" gives 414. We have eight buckets, and the remainder of 414 divided by 8 is 6. So "hail" goes into bucket 6, and whoever looks for it later calculates the same 6:

```python {file=buckets.py}
def put(buckets, key, value):
    bucket = buckets[number_of(key) % len(buckets)]
    for pair in bucket:
        if pair[0] == key:
            pair[1] = value
            return
    bucket.append([key, value])


def get(buckets, key):
    for pair in buckets[number_of(key) % len(buckets)]:
        if pair[0] == key:
            return pair[1]
    return None
```

Every bucket is a short list of pairs. The key is stored too, because two keys can meet in one bucket. That is a *collision*. The rest of the program counts the days with certain words and prints the buckets:

```console {os=all}
$ python3 buckets.py
0 []
1 [['peas', 12]]
2 [['rain', 210]]
3 [['pears', 9], ['spare', 1]]
4 []
5 []
6 [['hail', 3], ['frost', 48]]
7 [['snow', 31]]
3 None
```

![The key hail goes into the hash function, which gives 414 and the remainder 6. An arrow leads to bucket 6 of 8, which holds hail and frost. Bucket 3 holds pears and spare, three other buckets are empty.](../images/hash-table.svg)
*Figure: The key itself says where to look. In the red buckets two keys have met, and there the program has to compare them.*

This works well as long as the buckets are short. Two things ensure that. A real hash table grows: when it gets full, it takes a larger array and sorts everything in again. And its hash function spreads the keys better than ours, for which "pears" and "spare" are the same, since adding up does not care about the order of the letters. The maps of Go and Rust also deal with collisions in another way: the second key goes to another free place in the same array [5][7].

`lookup.py` asks a hundred times for a name that does not exist, once in a list and once in a hash table. (It also prints two lines for [a tree](#a-tree-for-searching). Planting the one with a million names takes about ten seconds.)

| 100 questions, in milliseconds | 100 names | 10,000 names | 1,000,000 names |
|---|---|---|---|
| list | 0.1046 | 4.9398 | 794.4310 |
| hash table | 0.0016 | 0.0012 | 0.0013 |

The second row does not grow. That is what you pay for with some empty buckets, with more memory than a list needs, and with the order. A hash table can tell you quickly whether "hail" is there. For "all words that begin with ha", it has to look at everything.

### Keys must not change

What would happen if a key changed after it was put in? It would lie in the wrong bucket, and nobody would find it again. So Python refuses keys that can change:

```python
>>> beds = {}
>>> beds[["beans", "peas"]] = 1
Traceback (most recent call last):
  ...
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
```

A *tuple*, a row of values in round brackets such as `("beans", "peas")`, is allowed, because it cannot be changed. Go does not accept a slice as a key either. In Rust, the map owns its keys, so nobody else can change them.

### No fingerprint

Chapter @first-program used another kind of hash: the checksum of a downloaded file. The name is the same, the task is not. Ask Python for the hash of a word, and start it twice:

```console {os=all}
$ python3 -c "print(hash('hail'))"
94003223579498031
$ python3 -c "print(hash('hail'))"
-1228063516580990599
```

Your numbers will be different again. Python mixes a random value into the hash of every string, a new one at each start [6]. Rust's `HashMap` does something similar [7]. The reason is an attack: somebody who can predict the buckets sends a service thousands of keys that all land in the same one. Then the fast table is a slow list again, and the service stands still.

So never store such a value in a file, and never compare it with that of another run. It is no fingerprint in another respect either:

```python
>>> hash(-1), hash(-2)
(-2, -2)
```

In a hash table, a collision costs a comparison. In a checksum, it would be a disaster, because a forged file could then have the number of the real one. A **cryptographic hash function** such as SHA-256 gives the same result everywhere, and nobody knows a practical way to find two inputs with the same one. It takes more time for that. The chapter ["Understanding and Using Cryptography"](https://github.com/rbe/security-book/blob/main/chapters/cryptography/content/cryptography.md) of the Security Book explains what it is used for.

| | Hash function of a map | Cryptographic hash function |
|---|---|---|
| Task | choose a bucket, quickly | recognize content again |
| Same input, another day | may give another number | gives the same number |
| Two inputs with one result | normal | must be practically impossible to find |
| In Python | `hash(...)` | `hashlib.sha256(...)` |

## Sets: every value once

Leave out the values of a hash table and keep only the keys, and you have a **set**: a collection in which every value occurs once. Which words does a note contain? For that question, "the" needs to be stored only once.

```python
>>> monday = {"rain", "beans", "rain"}
>>> tuesday = {"rain", "roses"}
>>> len(monday)
2
>>> monday & tuesday
{'rain'}
>>> monday - tuesday
{'beans'}
```

`&` gives what is in both, `|` what is in at least one, and `-` what is only in the first. `add` puts a value in. An empty set is written `set()`, because `{}` is an empty map.

A set has no places, so there is no `monday[0]`, and no order you can rely on. For strings, it may be another one at every start of Python, for the reason you have just read. If you print a set, use `sorted(...)`. Go has no set of its own, and people take a map whose values nobody looks at. Rust has `HashSet`.

An AI often writes `if name not in seen_list` inside a loop. With ten names, that is fine. With a hundred thousand, the table above shows what it costs, and the repair is to write `set()` in place of `[]` and `add` in place of `append`.

## Trees

So far, every value stood beside others. Folders are different: a folder contains folders, which contain folders. This is a **tree**, a structure of nodes in which each node can have several children, and each has exactly one parent, except for the *root* at the top. A node without children is a *leaf*. Programmers draw their trees with the root at the top. They do not get out much.

In chapter @functions-and-lists, you counted things in boxes with recursion. The same pattern walks through any tree: do something with the node, then call yourself for every child.

```python {file=tree.py}
def walk(folder, depth):
    files = 0
    for path in sorted(folder.iterdir()):
        if path.is_dir() and not path.is_symlink():
            print("    " * depth + path.name)
            files += walk(path, depth + 1)
        else:
            files += 1
    return files
```

`depth` is there only for the indentation. A *symlink* is a shortcut to another place. It could lead back up into the same folder, and then the tree would have a circle and the recursion no end. So we do not follow it.

Suppose Aunt Ottilie's niece has begun to sort the diary into folders by year, with one file, `plan.txt`, beside them. Try it with folders of your own:

```console {os=all}
$ python3 tree.py diary
1999
    spring
2000
Files: 5
```

Each call adds the numbers of its children and passes the sum up. Nobody has to know how deep the tree is, but it must not be deeper than Python's limit for waiting calls.

In part II, Aimee's query language turns each question into a tree.

### A tree for searching

A tree can also be made for finding things. Give each node at most two children, and put smaller values to its left and larger ones to its right. This is a **search tree**, here the simplest one, a *binary* search tree. A node is a map with three keys:

```python {file=search_tree.py}
def new_node(value):
    return {"value": value, "left": None, "right": None}


def side_for(node, value):
    if value < node["value"]:
        return "left"
    return "right"
```

To insert a value, go down, left or right at each node, until the place is free. If the value is there already, nothing happens. To look for one, go the same way:

```python {file=search_tree.py}
def insert(node, value):
    while value != node["value"]:
        side = side_for(node, value)
        if node[side] is None:
            node[side] = new_node(value)
        node = node[side]


def contains(node, value):
    while node is not None:
        if value == node["value"]:
            return True
        node = node[side_for(node, value)]
    return False
```

Every step down leaves a whole branch behind. And the tree can do what a hash table cannot, hand out its values in order: first everything on the left, then the node, then everything on the right. The recursion from above does it in one line:

```python {file=search_tree.py}
def in_order(node):
    if node is None:
        return []
    return in_order(node["left"]) + [node["value"]] + in_order(node["right"])
```

`plant` makes a tree from a list of values. The program then checks itself:

```python {file=search_tree.py}
    beds = ["hail", "dew", "rain", "beans", "frost", "peas", "snow"]
    tree = plant(beds)
    assert in_order(tree) == sorted(beds)
```

`assert` is followed by something that must be true at this point. If it is, nothing happens. If not, the program stops with an `AssertionError`. It is the shortest way to write down a proof, and you will meet it from now on wherever two ways must give the same result. It is for your own mistakes, though. Input from outside is checked with `if` and answered with a message, and Python can even be told to skip every `assert`, with `-O`.

Now put the same seven words in alphabetical order into a new tree. Draw it before you look at the figure.

![Two trees with the same seven words. On the left, hail is at the top with dew and rain below it, and beans, frost, peas and snow in the third row. On the right, beans is at the top and each word hangs to the right below the one before it, down to snow in the seventh row.](../images/balanced-tree.svg)
*Figure: Left, the words came in mixed order, and no search needs more than three looks. Right, they came sorted, and the tree is a linked list in disguise.*

A tree whose branches are all about equally long is called *balanced*. The other kind is *degenerate*, and its cause is the most ordinary input there is, a sorted file. `search_tree.py` plants 10,000 names both ways and asks a hundred times for the last one:

```console {os=all}
$ python3 search_tree.py
['beans', 'dew', 'frost', 'hail', 'peas', 'rain', 'snow']
frost: True fog: False
planting 10000 names ... 4.50 s
sorted:   71.4198 ms
planting 10000 names ... 0.02 s
shuffled: 0.0989 ms
```

The sorted one is about 700 times slower. Planting suffers in the same way, 4.5 seconds against 0.02: in the sorted case, every new name walks past all the names that are already there. Finished search trees therefore rearrange themselves while they grow. That takes more code than we want to show here, and it is a good reason to use a finished one. Rust's standard library has `BTreeMap` and recommends it when you want the keys sorted or need a range of them [8]. Python and Go have none in theirs.

With mixed input, this is the third row for the table of the hash table, from the same run of `lookup.py`:

| 100 questions, in milliseconds | 100 names | 10,000 names | 1,000,000 names |
|---|---|---|---|
| search tree | 0.0658 | 0.1275 | 0.1761 |

It grows, but slowly: a hundred times as many names cost a few steps more. For a single key, the hash table wins clearly. The tree wins with "all days from May to July", because it is in order, and databases use trees for that reason.

## Graphs

In a tree, exactly one way leads from the root to each node. The paths in Aunt Ottilie's garden do not keep to that:

```text
gate ---- shed ---- compost ---- bees
  |                    |
 pond ------------- roses
```

A **graph** consists of nodes and of connections between them, called *edges*, in any arrangement, circles included. Friends, web pages with links and train lines are graphs. You need no new structure to store one. A map from each node to the list of its neighbors will do:

```python {file=garden.py}
PATHS = {
    "gate": ["shed", "pond"],
    "shed": ["gate", "compost"],
    "pond": ["gate", "roses"],
    "compost": ["shed", "roses", "bees"],
    "roses": ["pond", "compost"],
    "bees": ["compost"],
}
```

What is the shortest way from the gate to the bees? Go to all neighbors of the gate first, then to all of *their* neighbors, and so on, like a ring that grows in water. The places still to be visited wait in a queue:

```python {file=garden.py}
def way(paths, start, goal):
    came_from = {start: None}
    waiting = deque([start])
    while waiting:
        place = waiting.popleft()
        for neighbor in paths[place]:
            if neighbor not in came_from:
                came_from[neighbor] = place
                waiting.append(neighbor)
    if goal not in came_from:
        return []
```

`came_from` notes for every place from where it was first reached. It has a second job. Without the line `if neighbor not in came_from`, the program would walk from the gate to the shed, back to the gate, to the shed, until somebody stops it. Whoever walks through a graph has to remember where they have been. An AI's version that lacks this memory works perfectly with every test that has no circle.

The rest follows the notes back from the goal and turns the list around:

```python {file=garden.py}
    steps = []
    while goal is not None:
        steps.append(goal)
        goal = came_from[goal]
    return steps[::-1]
```

```console {os=all}
$ python3 garden.py
['gate', 'shed', 'compost', 'bees']
```

The queue makes sure that this way has the fewest steps, because all places one step away are visited before those two steps away. With a stack, you would also reach the bees, but perhaps by way of the roses. If the edges have different lengths, counting steps is not enough.

## Build an inverted index for the notes

Back to the hail. Aimee has a map from the name of a note to its text. That answers "What is in this note?" The question was the other way round: "Which notes contain this word?" So turn the map around.

An **inverted index** says for every word in which documents it occurs. You know it from the last pages of a cookbook: "Zucchini: 14, 88, 203". Somebody read the whole book once so that you do not have to.

Two structures from this chapter are enough: a map whose values are sets. Save this as `index.py`:

```python {file=index.py}
def build(notes):
    index = {}
    for name, text in notes.items():
        for word in split(text):
            if word not in index:
                index[word] = set()
            index[word].add(name)
    return index
```

A set, because a note that mentions the terrace three times should be found once. Look at a very small index:

```python
>>> from index import build
>>> build({"a.txt": "Rain, then hail.", "b.txt": "Rain."})
{'rain': {'b.txt', 'a.txt'}, 'then': {'a.txt'}, 'hail': {'a.txt'}}
```

![Four words of the index on the left. Terrace leads to a set of three file names, café to a set of two. The other notes stand on the right in gray, and no arrow leads to them.](../images/index.svg)
*Figure: The search jumps to the word and finds the names there. How many other notes exist makes no difference.*

If several words are wanted, `&` finds the notes that have them all:

```python {file=index.py}
def lookup(index, words):
    # The words must come from split(), like those in the index.
    if len(words) == 0:
        return set()
    # A copy, so that nobody can change the index through the answer.
    names = index.get(words[0], set()).copy()
    for word in words[1:]:
        names = names & index.get(word, set())
    return names
```

A word that does not occur gets an empty set, and then nothing is left in the end, as it should be. The first comment is a rule for the caller. The index holds "terrace" in lower case, so a search for "Terrace" would find nothing.

### Aimee gets `search`

In `aimee.py`, delete the function `find` and the case `["find", word]`. This case takes its place:

```python {file=aimee.py}
        case ["search", *words]:
            # The same split as in the index: "Terrace?" becomes "terrace".
            wanted = split(" ".join(words))
            if len(wanted) == 0:
                sys.exit("I need at least one word to search for.")
            notes = read_notes(folder)
            names = lookup(build(notes), wanted)
            for name in sorted(names):
                print(f"{name}: {title_of(notes[name])}")
            print("Found:", len(names))
```

Above, add `from index import build, lookup`. `normalize` is no longer needed in the import from `text`. In `USAGE`, write `search WORD...` in place of `find WORD`.

```console {os=all}
$ python3 aimee.py --notes collection search terrace
2026-01-25-winter-terrace.txt: Terrace in winter
2026-05-23-terrace-boards.txt: Terrace boards
2026-06-11-roof-cafe.txt: Café on the roof
Found: 3
$ python3 aimee.py --notes collection search café terrace
2026-06-11-roof-cafe.txt: Café on the roof
Found: 1
$ python3 aimee.py --notes collection search terrace river
Found: 0
```

The first answer is the one `find` gave, and that is the proof you need after such a change. The last one is worth a thought. There is a note about a beer garden by the river where you can sit outside. It does not contain the word "terrace". The index finds words, not what you meant. Finding by meaning is a subject for part III.

### What the index costs

Aimee builds the index at every start, and for that it has to read and split every note, exactly as `find` did. For a single search, you have gained nothing. In the exercise you will see that it even takes a little longer.

An index pays off when it is built once and asked often. A program that stays running can do that, and in part II Aimee becomes one. Until then, you have gained the search for several words and a part that will not need changing.

The index has a second price. It is a copy of what the notes say, and copies get out of date. If a program that stays running adds a note and forgets the index, the note exists and cannot be found.

> **Remember:** An index moves work from the search to the time before it. It is worth it if you search much more often than the data changes.

## Abstract data types: what a structure promises

`aimee.py` calls `build` and `lookup`. It does not know that there are sets in a map. If you replace them with a search tree or a file on the disk, and the two functions still keep their promise, no line in `aimee.py` has to change.

That is an **abstract data type**: a kind of data that is described only by its operations and what they promise, while the way it is stored stays hidden. "Stack" is one. It promises that `pop` returns what was put in last. Whether an array or a linked list does the work is not part of the promise.

Barbara Liskov and Stephen Zilles described the idea in 1974, in a paper called "Programming with Abstract Data Types" [9]. The problem they solved was one of attention: whoever uses a stack should not have to think about how it is stored. From the idea came the programming language CLU, in which only the operations of a type can get at its stored form [10].

Python relies on your discipline here. Nothing stops `aimee.py` from writing `index["terrace"]`, and from that day on the inside of the index can no longer be changed freely. Even without bad intentions, the inside can leak out. Without the `.copy()` in `lookup`, a caller who removes a name from the answer would remove it from the index as well: two names, one set, as in chapter @memory.

This helps you when you give work to an AI. "Write me a queue for the jobs" leaves everything open. "It must have `add` and `next`, `next` returns the oldest job, and `next` on an empty queue returns `None`" is a promise that you can test, whatever is inside.

## Which structure for which task?

Ask first what the program does most often, and with how much data. Then look here:

| What you do most often | Structure | You pay with |
|---|---|---|
| keep a few named facts about one thing | record | a fixed shape |
| go through everything, or read by position | list | slow at the front, slow to search |
| take the newest first | stack: `append`, `pop` | access only at one end |
| take the oldest first | queue: `deque` | slow in the middle |
| take the smallest first, find the ten best | priority queue: `heapq` | everything but the smallest is out of order |
| look up by a key | map | memory, no sorted order |
| ask "is it there?", drop duplicates | set | memory, no order |
| keep sorted while adding, ask for ranges | search tree, a balanced one | slower than a map for one key |
| show what contains what | tree | circles are forbidden |
| show what is connected with what | graph: map of lists | you must remember where you have been |

With twenty values, take a list and think about something else. The left columns of the tables in this chapter show how little it matters there. The structure counts when the data grows, and then you should have measured, because the feeling for a millionth of a second is not something people are born with.

## Exercise: with and without the index

You will find out how much the index gains, when it gains nothing, and from when on it is worth building.

### Part A: estimate (10 minutes)

You have the times of `find` from the beginning of the chapter. Copy the table, and fill in the rest with estimates. An estimate may be wrong by a lot. It must only be written down.

| In milliseconds | 100 notes | 1,000 notes | 10,000 notes |
|---|---|---|---|
| `find` for "hail" | 6 | 62 | 573 |
| `build` | | | |
| `lookup` for "hail" | | | |

### Part B: measure (25 minutes)

Write `compare.py`. For each of the three sizes, it makes the notes, builds the index, and prints the three times. Import `find` from `slow.py` and use `milliseconds`.

Before you measure, let the program check that both ways find the same notes. A fast wrong answer is easy to achieve.

### Part C: a word that is everywhere (15 minutes)

"rain" occurs in almost every page of the diary. Will `lookup` for `["rain"]` also be independent of the number of notes? Predict, then measure.

### Part D: is it worth it? (10 minutes)

With 10,000 notes: after how many searches has building the index paid off? Then name one program for which you would *not* build one.

### Part E: a set in Go (20 minutes)

Go has no set, so build what you need from a map. Copy `unique.go` and `unique_test.go` from the repository. `unique` gets a list of words and shall return every word once, in the order in which the words first occur. For now it returns its input, and the test says so:

```console {os=all}
$ go test unique.go unique_test.go
--- FAIL: TestUnique (0.00s)
...
```

You need a `map[string]bool` for what you have seen, and `append` for the result. Change only `unique.go`, until the answer begins with `ok`. How such a test is written is the subject of chapter @first-tests.

<details>
<summary>Hints for the solution</summary>

**Part B.** One solution:

```python {file=compare.py}
for number in (100, 1000, 10_000):
    notes = make_notes(number)
    index = build(notes)
    # Both ways must find the same notes, or the times mean nothing.
    assert set(find(notes, "hail")) == lookup(index, ["hail"])
    print(number, "notes, in ms")
    print("  find  ", milliseconds(find, notes, "hail"))
    print("  build ", milliseconds(build, notes))
    print("  lookup", milliseconds(lookup, index, ["hail"]))
```

`find` returns a list and `lookup` a set, so `set(...)` makes them comparable. Our machine printed these times:

| In milliseconds | 100 notes | 1,000 notes | 10,000 notes |
|---|---|---|---|
| `find` | 5.8509 | 58.5951 | 590.3074 |
| `build` | 13.5996 | 72.7429 | 861.8479 |
| `lookup` | 0.0006 | 0.0003 | 0.0004 |

`build` grows like `find`, since it does the same splitting and a little more. `lookup` stays below a thousandth of a millisecond. At this size, the small differences in the last row are noise.

**Part C.** No. We measured 0.0019, 0.0136 and 0.2640 milliseconds. Finding the word is as fast as before, but its set has 9,865 names at the largest size, and `lookup` copies them all. The time depends on the length of the answer. That is still about two thousand times faster than `find`.

**Part D.** After two searches: 862 milliseconds for building against 590 for each `find`. No index is needed for a program that searches once and ends, such as Aimee today, or for data that changes more often than somebody asks.

**Part E.** Our version is in `unique_solution.go`:

```go {file=unique_solution.go}
func unique(words []string) []string {
	seen := map[string]bool{}
	var result []string
	for _, word := range words {
		if !seen[word] {
			seen[word] = true
			result = append(result, word)
		}
	}
	return result
}
```

A missing key gives `false`, the zero of `bool`, so the first question about each word needs no special case. If you used `slices.Contains(result, word)` in place of the map, the test is green too. It is the list from the beginning of this chapter, with its price.

</details>

### How to check your solution

- Your table has nine numbers and six estimates beside them. For the largest error, write down in one sentence what you had assumed.
- From 100 to 10,000 notes, `find` and `build` have become about a hundred times slower, `lookup` for "hail" has not.
- Counter-check: change `&` to `|` in `lookup`. Then `search café terrace` finds four notes and no longer one, but `compare.py` notices nothing, because it asks for one word only. What would you have to add to its check? Change it back afterwards.
- `go test unique.go unique_test.go` begins with `ok`. Counter-check: take out the line that sets `seen[word]`, and it must fail again.

## Summary

- A record holds fields that belong together. An array lies in one piece, so every place is reached at once, but inserting at the front moves everything.
- A linked list inserts without moving and has to walk to every place. Stack and queue differ only in who comes out first, and a priority queue hands out the smallest.
- A hash table calculates from the key where to look. Its hash function is made for speed and is no fingerprint.
- A tree has one way to each node, a graph has many, so remember where you have been. A search tree finds quickly and keeps the order, as long as it is balanced.
- An inverted index turns "note to words" into "word to notes". It costs time to build and is worth it when it is asked often.
- An abstract data type is a promise about operations. What keeps the promise can be exchanged.
- Estimate, then measure, and at more than one size, because only the growth tells you what will happen with more data.

You tell Aunt Ottilie: hail on 8 May, 12 June and 17 July 1999, found in less than a millionth of a second. She nods, takes the notebook of 1999 from the shelf and opens the last page. "Hail: 8 May, 12 June, 17 July", it says there, in pencil. She has kept an index for every year since the first one. How else would one find anything?

### Review questions

1. A program reads names from a file and appends each to a list if it is not in there yet. With 500 names it is quick, with 500,000 it takes many minutes. Why, and what do you change?
2. Why may a list not be a key in a Python map?
3. Somebody stores `hash(text)` of every note in a file, in order to see the next day which notes have changed. What will they see?
4. Which structure do you take for the pages that a browser returns to with its "Back" button?
5. A program that follows links from page to page never ends. What is probably missing?
6. An AI offers you an inverted index for a script that searches ten notes once a day. What do you answer?
7. A program reads a sorted list of names into a simple binary search tree. Why is it slow, and what would help?

<details>
<summary>Answers</summary>

1. For each new name, `in` walks through the whole list, which gets longer and longer. A set finds out at once. If the order matters, keep the list as well and ask the set.
2. A list can change. Then its hash would no longer fit the bucket in which it lies, and it could not be found.
3. That all of them have changed, because Python calculates other values for strings at each start. For this task, take `hashlib.sha256`.
4. A stack. The page visited last comes back first.
5. The memory of the places already visited. Links form a graph, and it has circles.
6. No, thank you. Building it costs as much as the search, and with ten notes both are over before you notice.
7. Each name is larger than all before it, so the tree becomes a chain. Take a tree that balances itself, or shuffle the names first.

</details>

### New terms

data structure, record, struct, array, linked list, stack, queue, priority queue, hash table, cryptographic hash function, set, tree, search tree, graph, inverted index, abstract data type. Short explanations are in the glossary (chapter @glossary).

### What comes next

`lookup` got a comment: the words must come from `split`. Nobody checks that. Whoever calls `lookup(index, "terrace")` with a string and not a list gets no error, only an empty answer, because Python looks for the letters t, e, r. A wish in a comment is a weak promise. Chapter @types shows how to make a promise that a machine enforces.

## Sources {-}

1. Python documentation, "Design and History FAQ", <https://docs.python.org/3/faq/design.html>
2. Rust documentation, standard library, `LinkedList`, <https://doc.rust-lang.org/std/collections/struct.LinkedList.html>
3. Python documentation, "collections: Container datatypes", <https://docs.python.org/3/library/collections.html>
4. Python documentation, "heapq: Heap queue algorithm", <https://docs.python.org/3/library/heapq.html>
5. Michael Pratt: "Faster Go maps with Swiss Tables", The Go Blog, 26 February 2025, <https://go.dev/blog/swisstable>
6. Python documentation, "Data model", method `object.__hash__`, <https://docs.python.org/3/reference/datamodel.html#object.__hash__>
7. Rust documentation, standard library, `HashMap`, <https://doc.rust-lang.org/std/collections/struct.HashMap.html>
8. Rust documentation, standard library, module `collections`, <https://doc.rust-lang.org/std/collections/index.html>
9. Barbara Liskov: "The Power of Abstraction", slides of a talk, October 2010, <https://web.stanford.edu/class/ee380/Abstracts/110420-turing-10-slides.pdf>
10. Barbara Liskov, Alan Snyder, Russell Atkinson, Craig Schaffert: "Abstraction Mechanisms in CLU", Communications of the ACM 20(8), 1977, <https://web.eecs.umich.edu/~weimerw/2008-615/reading/liskov-clu-abstraction.pdf>

Aunt Ottilie, her garden, her diary and all notes are invented.
