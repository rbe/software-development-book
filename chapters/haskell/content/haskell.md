# Guest: Haskell, pure and lazy

**Learning goal:** After this chapter you can read a short Haskell program and explain what is gained when functions have no side effects.

**Prerequisites:** chapters @types, @styles, @first-tests and @query-language, chapter @concurrency, and the folder `aimee` with the folder `collection` in it. You install Haskell at the start. Part D of the exercise needs Python and Aimee's `ranking.py`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with GHC 9.10.3, QuickCheck 2.15.0.1 and Python 3.14.4. The times and the memory were measured on a virtual machine with an Intel Xeon at 2.1 GHz. The hints for macOS and Windows come from the manual of GHCup and were not tried out. State: December 2026.

## Nothing ever changes: programming without assignment

Ruben has asked an AI to tidy up the queries that Aimee receives. `not not terrace` is just `terrace`, says the answer, and then: "`not since:2026-06` means the same as `before:2026-06`, so it can be written more simply." There is a function that does both, and it comes with five tests. All five are green.

It sounds right. Whatever is not from June or later must be from before June. Ruben's finger is above the Enter key.

"The same for which notes?" asks Marit from the other desk.

"For all."

"You have tested five."

The tool to find out who is right comes from Haskell, the third guest of this book. A committee began to design the language in 1987, because there were more than a dozen similar ones, and named it after the logician Haskell B. Curry [1]. Its main idea is strict: a function calculates, and that is all it does.

### Install it

**Linux:** The compiler is called GHC. With the test library QuickCheck it takes about 1 GB:

```console {os=Linux}
$ sudo apt install --no-install-recommends ghc libghc-quickcheck2-dev
```

**macOS and Windows:** The installer GHCup fetches GHC and the tool `cabal` [2]. In the folder `haskell` that you make next, `cabal install --lib QuickCheck --package-env .` adds the library.

Make a folder beside `aimee` and start the REPL, which is called GHCi. You are in `aimee`:

```console {os=all}
$ cd ..
$ mkdir haskell
$ cd haskell
$ ghci
```

### An equation is no order

Predict the last answer. Python would say `[0, 1, 2]`:

```haskell
ghci> numbers = [1, 2, 3]
ghci> numbers = 0 : numbers
ghci> take 3 numbers
[0,0,0]
```

`:` puts a value in front of a list, and `take 3` takes the first three. In Python, `=` is an order: calculate the right side, then store it under the name. In Haskell, `=` is an equation: `numbers` *is* a 0 followed by `numbers`. The second line has nothing to do with the first. It defines a new list, which consists of zeros without end.

There is no order for "change this value", so there is no `count += 1` and no loop that counts. What a loop does elsewhere, a recursion does here, or a function such as `map` that hides one:

```haskell
ghci> total [] = 0; total (x : rest) = x + total rest
ghci> total [30, 12, 8]
50
```

Two equations: the total of an empty list is 0, and the total of a list that begins with `x` is `x` plus the total of the rest. Functions are called without parentheses, so `total rest` is Python's `total(rest)`. Parentheses only group.

In the chapter before this one, activities got in each other's way because they changed the same value. Where nothing changes, calculations can run in any order, or at the same time.

## Pure functions as the rule

Chapter @styles called a function pure when the same inputs always give the same result and nothing outside changes. In Python, that is a good habit. In Haskell, it is how functions are.

The gain has a name of its own. If `total [30, 12, 8]` is 50, you may write 50 wherever the call stands, and the other way round. This is **referential transparency**: an expression can be replaced by its value without changing what the program does. With Python's `input()` that fails: put the `"yes"` it returned in its place, and you have another program.

So you can reason about a program as in school algebra, without asking what ran before. Ruben's claim has exactly this form. If you work alone, such a function is a relief: you can understand it, test it and reuse it by itself.

For one function, everything depends on this. The chapter ["Understanding and using cryptography"](https://github.com/rbe/security-book/blob/main/chapters/cryptography/content/cryptography.md) of the Security Book uses a hash function as a fingerprint of data. (For now, you will find only the German text there.) Same data, same fingerprint. If the function looked at the clock as well, a comparison would prove nothing.

John Hughes, one of the makers of Haskell, asked in a paper from 1984 what is really gained. "No side effects" only says what is missing. Hughes's answer: you can only divide a problem as well as you can glue the parts together again, and functional languages have two new kinds of glue [3]. One is functions that take functions, as in chapter @styles. The other is laziness.

## Side effects are visible in the type

A program that only calculates tells nobody the result. Haskell does read files and print. But it writes on the label who does so. Ask GHCi for the type of something with `:type`. `::` means "has the type":

```haskell
ghci> :type reverse
reverse :: [a] -> [a]
ghci> :type getLine
getLine :: IO String
ghci> :type readFile
readFile :: FilePath -> IO String
```

`reverse` makes a list from a list. `getLine` is no `String`. It is an `IO String`: an action that delivers a string *when it is carried out*. They do not mix:

```haskell
ghci> "Hello " ++ getLine
<interactive>:9:13: error: [GHC-83865]
    • Couldn't match expected type: [Char]
                  with actual type: IO String
```

`++` joins two lists, and a string is a list of characters. An action is not its result, just as a recipe is not a cake. To get at the result, you must be in an action yourself. This is one, from the file `Search.hs`:

```haskell {file=Search.hs}
readNote :: FilePath -> String -> IO (String, Note)
readNote folder name = do
  text <- readFile (folder ++ "/" ++ name)
  return (name, Note (dateIn name) (wordsIn text))
```

`do` lines up actions, and `<-` gives the result of one a name. (`return` only wraps a value here: an action that does nothing and delivers it.) The type in the first line admits it: `IO`. `wordsIn :: String -> [String]`, called in the last line, has no `IO` in its type, so it cannot read a file, ask the clock or send your notes to anybody.

"Functional core, imperative shell" was a recommendation in chapter @styles. Here, the compiler draws the line. When an AI gives you two hundred lines, look at the types first. What has no `IO` can only be wrong.

There are back doors, among them a function with the honest name `unsafePerformIO`. And the type does not tell you everything: a pure function can still stop with an error or run forever.

## Lazy evaluation: only when needed

`[1 ..]` is the list of all numbers from 1 on. `(^ 2)` is the function that squares its input:

```haskell
ghci> squares = map (^ 2) [1 ..] :: [Int]
ghci> take 5 squares
[1,4,9,16,25]
ghci> takeWhile (< 50) squares
[1,4,9,16,25,36,49]
```

The first line asks for infinitely many squares, and it is finished at once. **Lazy evaluation** means that an expression is calculated only when somebody needs its value, and then only as far as needed. The result is kept. GHCi can show how much of a list exists already, with an underscore for what is still open:

```haskell
ghci> :sprint squares
squares = 1 : 4 : 9 : 16 : 25 : 36 : 49 : 64 : _
```

Why is the 64 there, although nobody got to see it? `takeWhile` had to look at it to know that it is too big.

![Three rows of nine cells for the list squares. After the definition, all cells are open. After take 5, the cells 1, 4, 9, 16 and 25 are computed. After takeWhile below 50, the cells 36, 49 and 64 are new, and 64 is marked as computed but not wanted. The rest stays open.](../images/lazy-evaluation.svg)
*Figure: Each question computes only the cells that it needs. What is there already is used again.*

This is Hughes's second glue. One part of the program makes all candidates, another one chooses, and neither knows of the other [3]. In most languages, the rule for stopping sits in the middle of the loop that makes them.

Laziness also explains the purity. If nobody can say when, or whether, an expression is calculated, then a `print` inside it would appear at some moment or never. The makers of Haskell write that laziness kept the language pure, where others could not resist the temptation of side effects [4]. Python has laziness on request, in `map` and `filter`, and Rust's iterators are lazy too [5].

## Type inference at full strength

In chapter @types, Rust worked out the types inside a function, and you wrote those at its border. Haskell can work out both. Define a function and ask:

```haskell
ghci> swap (x, y) = (y, x)
ghci> :type swap
swap :: (b, a) -> (a, b)
ghci> count wanted found = length (filter (== wanted) found)
ghci> :type count
count :: Eq a => a -> [a] -> Int
```

The small letters are gaps, as in a generic type. `swap` works for any two types, and the compiler noticed that you do not care which. `count` compares, so its `a` must be a type that knows equality. That is what `Eq a =>` says. The compiler looks for the *most general* type that fits: Milner's work from chapter @types, applied to the whole program.

A type also says what a function can do. What could a function of the type `a -> a` be, if it knows nothing about `a`? It can only return its input. (Or stop with an error, or never return.) And `(a -> b) -> [a] -> [b]`? You have known that one since chapter @styles. In a file, people still write the type above every function, as a promise that the compiler checks.

## Pattern matching and currying

Now Aimee's queries. Create `Query.hs`. (The complete files are in the folder `haskell` of the repository [software-development-examples](https://github.com/rbe/software-development-examples), there without the two faults that you will find in this chapter.)

```haskell {file=Query.hs}
module Query where

data Query
  = Word String
  | And Query Query
  | Or Query Query
  | Not Query
  | Since String
  | Before String
  deriving (Show, Eq)
```

A query is a word, *or* two queries joined by `And`, and so on: a sum type from chapter @types. In Go, the same tree took an interface and six structs. A note is a record. Its date may be missing, and `Maybe String` is what Rust calls `Option<String>`, with `Just` and `Nothing` for `Some` and `None`:

```haskell {file=Query.hs}
data Note = Note { date :: Maybe String, wordsOf :: [String] }
  deriving (Show, Eq)
```

The interpreter has one equation for each kind of node:

```haskell {file=Query.hs}
matches :: Query -> Note -> Bool
matches (Word w) note = w `elem` wordsOf note
matches (And left right) note = matches left note && matches right note
matches (Or left right) note = matches left note || matches right note
matches (Not inner) note = not (matches inner note)
matches (Since day) note = maybe False (>= day) (date note)
matches (Before day) note = maybe False (< day) (date note)
```

**Pattern matching** chooses a case by the shape of a value and gives names to its parts in the same step. Rust and Python do it with `match`. If you forget a line, `ghc -Wall` warns `Pattern match(es) are non-exhaustive` and names the missing case `(Not _) _`.

The last two lines read: without a date `False`, otherwise compare it. This is Aimee's own rule: a note without a date fits neither `since:` nor `before:`.

### One input at a time

Look at the type once more: `Query -> Note -> Bool`, with two arrows. What if you give only the first input?

```haskell
ghci> :load Query.hs
ghci> :type matches (Word "roof")
matches (Word "roof") :: Note -> Bool
```

You get a function that waits for the note. Every function in Haskell takes one input. If it needs two, it takes the first and returns a function for the second. This is **currying**, named after Haskell Curry, though the idea is older and goes back to Moses Schönfinkel and Gottlob Frege [4]. The saved query from chapter @racket is free here: `outside = matches (And (Word "terrace") (Not (Word "winter")))`, and `filter` takes it as it is.

With such pieces, a ranking is built by plugging functions together. Here is a small one that counts wanted words:

```haskell
module Rank where

import Data.List (sortOn)

score :: [String] -> [String] -> Int
score wanted found = length (filter (`elem` wanted) found)

rank :: [String] -> [(String, [String])] -> [String]
rank wanted = map fst . sortOn (negate . score wanted . snd)
```

The dot joins two functions, and you read from right to left: take the words of the note (`snd`, the second of the pair), score them, turn the sign round so that the best comes first, sort by that, and keep the names (`fst`). Save it as `Rank.hs`:

```haskell
ghci> :load Rank.hs
ghci> rank ["roof"] [("bins", ["bins"]), ("cafe", ["roof", "terrace"])]
["cafe","bins"]
```

Each piece can be tried alone. There is a mistake in it all the same, and you will find it in the exercise.

## Type classes and traits

`count` worked for every type with equality. In Haskell, `Eq` is a **type class**: a set of operations that a type can promise to have. You can write your own, for example for things that have a label:

```haskell {file=Query.hs}
class Label a where
  label :: a -> String
```

```haskell {file=Query.hs}
instance Label Query where
  label (Word w) = w
  label (And left right) = "(" ++ label left ++ " and " ++ label right ++ ")"
```

The other four lines are alike; copy them from the repository. The *instance* says how a query keeps the promise: it prints a tree as Aimee's `--tree` does.

This is the trait `Label` from chapter @types, with other words: `class` for `trait`, `instance` for `impl ... for`. Rust's manual names Haskell's type classes among its influences [6]. A class here has nothing to do with the classes of chapter @styles.

For the common ones, `deriving (Show, Eq)` lets the compiler write the instances, as `#[derive(...)]` does in Rust. Philip Wadler had the idea of type classes and worked it out with Stephen Blott, at first to give `==` and `+` a decent place in the language [4].

One thing goes further than an interface in Go: the compiler can choose by the type of the *result* that is wanted. "Give me a random value" can deliver a query in one place and a note in another. The tests below need that.

## Monads without mystery

Where does Emil get off the tram? You need the street first, then the stop, and either may be missing:

```haskell
ghci> streets = [("Emil", "Mill Street"), ("Jana", "Harbor Road")]
ghci> stops = [("Mill Street", "Old Mill")]
ghci> lookup "Emil" streets
Just "Mill Street"
```

The second step needs a `String`, and the first one delivers a `Maybe String`. In Go, `if err != nil` would stand between them. Here is an operator that does this joining, written `>>=` and called "bind". `\street -> ...` is a `lambda`:

```haskell
ghci> lookup "Emil" streets >>= \street -> lookup street stops
Just "Old Mill"
ghci> lookup "Jana" streets >>= \street -> lookup street stops
Nothing
```

If the first step finds something, `>>=` unwraps it and gives it to the second. If not, it stops with `Nothing`. Rust's `and_then` does the same, and `?` is its short form.

Actions have the same need. The second step wants a `String`, and the first one is an `IO String`:

```haskell
ghci> readFile "Rank.hs" >>= putStr
```

And lists have it too, where a step may have several results:

```haskell
ghci> [1, 2, 3] >>= \n -> [n, n * 10]
[1,10,2,20,3,30]
```

A **monad** is a type with a rule for chaining steps, where the next step uses the result of the one before. It needs `>>=` and a way to wrap a plain value, which is `return`. Three laws make sure that chains hold no surprises [7]. The rule differs from type to type:

| Type | What `>>=` does between two steps |
|---|---|
| `Maybe` | stops when nothing is there |
| `IO` | carries out the first action, then the second |
| list | does the next step for every result and joins the lists |

`Monad` is a type class with an instance for each of them. The `do` in `readNote` is another way to write `>>=`, so it works for `Maybe` as well. The word comes from mathematics, from category theory. Eugenio Moggi applied it to programs, and Philip Wadler showed what programmers can do with it [7]. You can use it without the mathematics.

## Property-based tests: let the machine find the counterexample

Back to Ruben. Here is the suggested function, translated to our tree. Add it to `Query.hs`:

```haskell
simplify :: Query -> Query
simplify (Not (Not inner)) = simplify inner
simplify (Not (Since day)) = Before day
simplify (Not (Before day)) = Since day
simplify (Not inner) = Not (simplify inner)
simplify (And left right) = And (simplify left) (simplify right)
simplify (Or left right) = Or (simplify left) (simplify right)
simplify other = other
```

Copy `Search.hs` and `Check.hs` from the repository. `Search.hs` reads a folder and has a function `search`. `<-` works in GHCi too:

```haskell
ghci> :load Search.hs
ghci> notes <- readNotes "../aimee/collection"
ghci> query = And (Word "terrace") (Not (Since "2026-06"))
ghci> search (simplify query) notes == search query notes
True
```

Forty notes, the same hits. But Marit's question was about *all* notes. A **property-based test** states what must hold for every input, and lets the machine look for an input that breaks it. The property is an ordinary function with a yes or no. It is in the file `Check.hs`:

```haskell {file=Check.hs}
sameAnswer :: Query -> Note -> Bool
sameAnswer query note = matches (simplify query) note == matches query note
```

Here referential transparency pays: nothing has to be set up or cleaned away, however often you ask. Koen Claessen and John Hughes built QuickCheck on this in 2000. "It is generally accepted that pure functions are much easier to test than side-effecting ones", their paper says [8].

QuickCheck must know how to invent notes and queries. That is the type class `Arbitrary`, with a random value for each type:

```haskell {file=Check.hs}
import Query
import Test.QuickCheck

word, day :: Gen String
word = elements ["roof", "terrace", "winter"]
day = elements ["2026-05-14", "2026-06-11", "2026-07-03"]

instance Arbitrary Note where
  arbitrary = Note <$> oneof [return Nothing, Just <$> day] <*> listOf word
  shrink (Note d found) = [Note d fewer | fewer <- shrinkList (const []) found]
```

A `Gen String` is a recipe for random strings. The line with `arbitrary` says: make a `Note` from either no date or a day, and from a list of words. `<$>` and `<*>` put the random parts into place. Only three words and three days are used, so that queries and notes meet often. `shrink` offers smaller versions of a value, here with fewer words. The instance for `Query` builds random trees in the same way, and `main` consists of `quickCheck sameAnswer`.

Write down what you expect, then run it:

```console {os=all}
$ runghc Check.hs
*** Failed! Falsified (after 5 tests and 3 shrinks):
Not (Before "2026-06-11")
Note {date = Nothing, wordsOf = []}
```

Your numbers and dates will differ, and it may show `Since` in place of `Before`. What remains is a note **without a date**. For it, `before:2026-06-11` is false, so `not before:2026-06-11` is true, and `since:2026-06-11` is false again. The query and its "simplification" disagree. All forty notes of the collection have a date, and so had the five in the green tests. Ruben's own lease and recipes do not. They would have vanished from the search without a message.

QuickCheck had first found a larger example and then made it smaller, step by step, as long as it still failed. This is called *shrinking*.

The two rules have to go. Delete both lines and run it again:

```console {os=all}
$ runghc Check.hs
+++ OK, passed 100 tests.
```

### What a hundred green cases say

Put the two wrong rules back for a moment, and change the generator so that every note has a date: `(Just <$> day)` in place of the `oneof`. Again it says `+++ OK, passed 100 tests.` The machine finds only what your generator can make. About the rest, a hundred cases prove nothing. Dijkstra's sentence from chapter @first-tests still stands.

The hard part is to think of a property. These fit often:

- There and back: read what you printed, and get the same tree.
- Two ways, one result, as above.
- Something is preserved: sorting loses no note.

With an AI, this is a good division of work. If it writes code and tests together, it may repeat its own mistake in both. You write the property, in one line, and it does not care who wrote the function.

The idea has spread. Python has Hypothesis [9], Rust a crate that is called quickcheck as well [10], and Go's test tool has fuzzing, which changes inputs until something breaks [11].

> **Remember:** An example shows one case that you thought of. A property describes all of them, and a random search looks where you did not.

## The price of purity

Even experienced programmers find it hard to predict how much memory a lazy program needs [4]. Add up ten million numbers, in `Fold.hs`:

```haskell {file=Fold.hs}
main :: IO ()
main = print (foldl (+) 0 [1 .. 10000000 :: Int])
```

`foldl` starts with 0 and adds one number after the other. But nobody needs the sum before the end, so Haskell writes down `((0 + 1) + 2) + 3 ...` ten million times and only then begins to calculate. `+RTS -s` prints a report about memory and time:

```console {os="Linux, macOS"}
$ ghc Fold.hs
$ ./Fold +RTS -s
50000005000000
[...]
            1159 MiB total memory in use (0 MiB lost due to fragmentation)
[...]
```

**Windows:** The second command is `.\Fold.exe +RTS -s` there.

More than a gigabyte for one sum. With `foldl'`, which calculates at every step, it is 6 MiB, and 0.1 seconds in place of 2.4. (`Strict.hs` has this version.) With the option `-O`, `Fold.hs` also needed only 6 MiB, because the compiler saw it by itself. One character or one option decides, and the result does not tell you.

There is more on the bill. One `print` in the middle of a calculation changes the types of all its callers, and the error messages speak of types that you have never written.

Should Aimee be rewritten in Haskell? No. The ideas travel without the language:

| Idea | Python | Go | Rust |
|---|---|---|---|
| Lazy evaluation | generators, `map`, `filter` | by hand | iterators [5] |
| Patterns, checked for gaps | `match`, checked only by extra tools | not checked | `match` |
| Type classes | `Protocol`, roughly | interfaces, roughly | traits [6] |

## Exercise: types, endless lists and a ranking with a fault

### Part A: be the compiler (15 minutes)

Write down the type of each function before you ask GHCi with `:type`:

```haskell
second (x, y) = y
twice f x = f (f x)
both f (x, y) = (f x, f y)
choose yes no answer = if answer then yes else no
among wanted found = length (filter (== wanted) found) > 0
```

### Part B: endless, without hanging (10 minutes)

Define `squares` as above. Which of these come back, and which hang? Ctrl and C stops a calculation.

1. `take 3 (filter (< 10) squares)`
2. `take 4 (filter (< 10) squares)`
3. `length squares`
4. `length (take 7 squares)`

Then find the first square above 1000, and the first three that can be divided by 7. ``n `mod` 7`` is the remainder.

### Part C: the fault in the ranking (25 minutes)

The order in which notes are read must not change the order of the hits. Write this down as a property `sameOrder` for `rank`, with `reverse`. Begin `RankCheck.hs` with these lines, which make lists of notes:

```haskell {file=RankCheck.hs}
import Rank
import Test.QuickCheck

notes :: Gen [(String, [String])]
notes = listOf ((,) <$> name <*> listOf word)
  where
    name = elements ["bins", "cafe", "pool"]
    word = elements ["roof", "winter"]
```

`quickCheck (forAll notes sameOrder)` uses them. Predict, run, explain the counterexample, and repair `rank`.

### Part D: on your own, in Python (20 minutes)

`distance` in Aimee's `ranking.py` counts the changes from one word to another. Which property connects `distance(a, b)` with `distance(b, a)`? Test it with a hundred random pairs, using only `random` and `assert`. Then put a fault into `distance`. If your property does not notice, look for a second one. There is no solution here.

<details>
<summary>Hints for the solution</summary>

**Part A.** The letters may be other ones, only the pattern counts:

```text
second :: (a, b) -> b
twice :: (t -> t) -> t -> t
both :: (t -> b) -> (t, t) -> (b, b)
choose :: p -> p -> Bool -> p
among :: Eq a => a -> [a] -> Bool
```

In `twice`, the result of `f` goes into `f` again, so both are the same type.

**Part B.** 1 and 4 come back, with `[1,4,9]` and `7`. 2 looks for a fourth square below 10 forever, because nobody told it that squares only grow (`takeWhile` would stop). 3 counts without end. The searches: `take 1 (filter (> 1000) squares)` gives `[1024]`, and ``take 3 (filter (\n -> n `mod` 7 == 0) squares)`` gives `[49,196,441]`.

**Part C.** The property:

```haskell {file=RankCheck.hs}
sameOrder :: [(String, [String])] -> Bool
sameOrder found = rank ["roof"] (reverse found) == rank ["roof"] found
```

One counterexample was `[("bins",[]),("pool",[])]`: two notes with the same score. `sortOn` leaves them in the order in which they came. In chapter @algorithms, Aimee settled this by the name, and so does the repaired version:

```haskell {file=Rank.hs}
rank :: [String] -> [(String, [String])] -> [String]
rank wanted notes = map fst (sortOn best notes)
  where best (name, found) = (negate (score wanted found), name)
```

</details>

### How to check your solution

- In part C, `runghc RankCheck.hs` first shows a counterexample with two equal scores, and after the repair `+++ OK, passed 100 tests.`
- Counter-check: take `name` out of `best` again. The test must fail.

## Summary

- In Haskell, `=` is an equation. Nothing is assigned, so an expression can be replaced by its value. That is referential transparency.
- Side effects are allowed where the type says `IO`. A function without it can only calculate.
- Lazy evaluation computes only what is needed. It separates making from choosing, and its price is memory that is hard to foresee.
- The compiler finds the most general type by itself. Type classes are the ancestors of Rust's traits. A monad is a rule for chaining steps.
- A property-based test looks for a counterexample to a statement about all inputs. It is as good as its generator.

Ruben deleted two lines and kept the property. The next suggestion of the AI will have to pass it, too.

### Review questions

1. Why may you not replace Python's `input()` by its value?
2. What do you know about a function of the type `String -> Int` that you do not know about one of the type `String -> IO Int`?
3. What have `Maybe` and `IO` in common?
4. A property has passed a hundred random cases. What do you look at before you trust it?

<details>
<summary>Answers</summary>

1. It depends on the person at the keyboard. The next call may return something else, so it is not referentially transparent.
2. It touches no file, no clock and no network, and it gives the same number for the same string every time.
3. A rule for chaining steps in which the next one uses the result of the last. That makes them monads.
4. At the generator: can it make the unpleasant cases, such as empty, missing and equal values? Then at a counter-check: does the property fail when you put in a fault?

</details>

### New terms

referential transparency, lazy evaluation, pattern matching, currying, type class, monad, property-based testing. Short explanations are in the glossary (chapter @glossary).

### What comes next

A pure function answers the same question in the same way, at any time. A computer at the other end of a cable promises nothing of the kind: it may answer late, differently or never. In the chapter "Networking: programs talk to each other", Aimee opens a door to such a world, and most of the work is in the `IO`.

## Sources {-}

1. Haskell 2010 Language Report, "Preface", <https://www.haskell.org/onlinereport/haskell2010/haskellli2.html>
2. GHCup, "Installation" and "First steps", <https://www.haskell.org/ghcup/install/>
3. John Hughes: "Why Functional Programming Matters", written in 1984, published in The Computer Journal in 1989, <https://www.cse.chalmers.se/~rjmh/Papers/whyfp.html>
4. Paul Hudak, John Hughes, Simon Peyton Jones, Philip Wadler: "A History of Haskell: Being Lazy With Class", 2007, sections 3.1 to 3.3, <https://www.cse.sc.edu/~mgv/csce590f20/haskell/historyOfHaskell2007.pdf>
5. Steve Klabnik, Carol Nichols, Chris Krycho: The Rust Programming Language, "Processing a Series of Items with Iterators", <https://doc.rust-lang.org/book/ch13-02-iterators.html>
6. The Rust Reference, chapter "Influences", <https://doc.rust-lang.org/reference/influences.html>
7. Philip Wadler: "Monads for functional programming", <https://plv.mpi-sws.org/plerg/papers/monads-for-fp.pdf>
8. Koen Claessen, John Hughes: "QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs", ICFP 2000, <https://www.cs.tufts.edu/comp/150FP/archive/john-hughes/quick.pdf>
9. Hypothesis, README, <https://github.com/HypothesisWorks/hypothesis>
10. quickcheck for Rust, README, <https://github.com/BurntSushi/quickcheck>
11. Go documentation, "Go Fuzzing", <https://go.dev/doc/security/fuzz/>

Ruben, Marit, the AI's suggestion, the tram stop and all notes are invented.
