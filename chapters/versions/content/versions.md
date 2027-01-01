# Git: keeping versions

**Learning goal:** After this chapter you can work with Git, undo a mistake and find the change that introduced it.

**Prerequisites:** chapter @first-tests, and your folder `aimee` as that chapter left it, with all tests green.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Git 2.53.0, Python 3.14.4 and pytest 9.0.2. On 1 January 2027, the programs also passed their tests on macOS and Windows. The ways to install Git there are taken from the book "Pro Git", and nobody has followed them by hand. Nothing was sent to GitHub or a similar service, so what the text says about them comes from their documentation. State: December 2026.

## final_v3_really_final: why you need versions

Oskar is in charge of the raffle at the summer festival. The program that draws the winning tickets is his own, and he has improved it every year. Ten minutes before the draw, he opens the folder:

```console {os=all}
$ ls
raffle.py
raffle_final.py
raffle_final_v3_really_final.py
raffle_new.py
raffle_old_but_works.py
```

He starts the one that sounds most final. It puts 299 tickets into the drum. 300 were sold. "Old but works" puts in 300, but still has last year's prizes. Which of the others has both? What was changed in `new`, and is it newer than `final`? The files do not say. Oskar takes the old one and crosses out the wrong prizes with a pen.

A copy with a new name is a good idea that was not taken far enough. Nobody knows when it was made, why, and from which other copy.

A **version control system** takes over this work. It keeps every state of a folder that you tell it to keep, with date, author and reason, and it can compare any two of them and bring any of them back. This book uses **Git**. Linus Torvalds and the other developers of Linux built it in 2005, when they could no longer use their previous system free of charge [1].

With Git you can try anything, because there is always a way back. That holds for your own ideas and even more for those of an AI. It can change ten files in a few seconds, and Git shows you every line that is different from before.

### Install Git and introduce yourself

**Linux:** On Ubuntu, `sudo apt install git` fetches it.

**macOS:** Git belongs to Apple's developer tools, which you may have installed for Rust. Type `git --version`. If Git is missing, the system offers to install it [2].

**Windows:** There is an installer on git-scm.com [2].

Then tell Git your name and your e-mail address, once for this computer. It writes both into every state it keeps. The third line sets the name of the main line of work, which we come to later:

```console {os=all}
$ git config --global user.name "Kim Example"
$ git config --global user.email kim@example.org
$ git config --global init.defaultBranch main
```

> **Careful:** Whoever gets your history also gets this address. If you want to publish your work one day, use one that may be public.

## Commits: what they really are

Go into the folder `aimee` and turn it into a **repository**, a folder whose history Git keeps:

```console {os=all}
$ git init
Initialized empty Git repository in /home/you/aimee/.git/
$ git status --short
?? __pycache__/
?? aimee.py
?? collection/
...
?? notes/
?? practice/
...
```

The history will live in the hidden folder `.git`. Your files stay where they are. `git status` is the command to type whenever you are not sure what is going on. The two question marks mean that Git sees something it does not know yet.

Two things on this list should give you a pause. `notes` holds your own notes, and they are nobody else's business. `__pycache__` is made by Python and made again when needed. Git leaves out what is listed in a file with the name `.gitignore`. Create it before anything else:

```text {file=.gitignore}
# Private: your own notes, and the copy for trying things out
/notes/
/practice/

# Keys and passwords
.env

# Made by programs, and made again at any time
__pycache__/
*.exe
/splitter/split
/splitter/split-*
```

A slash in front means "only here, beside this file", and a slash at the end means "a folder" [3]. The star stands for any characters. If you built other programs in chapter @memory, add their names. Add `/old-notes.txt` too if you still have it from chapter @files-and-errors, because it holds your private notes.

Run `git status --short` again. `notes`, `practice` and `__pycache__` must be gone, and `.gitignore` itself appears. Only then go on:

```console {os=all}
$ git add .
$ git commit -m "Aimee at the end of part I"
[main (root-commit) 37d5d7f] Aimee at the end of part I
 58 files changed, 774 insertions(+)
```

Your numbers will differ. These are the two steps of every commit. `git add` chooses what goes into the next one, and the dot means everything in this folder. `git commit` stores it, with the message after `-m`. The waiting room between the two is called the *staging area*. It lets you take only two of five changed files.

A **commit** is a kept state of the whole folder, with author, time, message and the commit before it.

### The second commit

A repository should tell a stranger what it is. Make a file `README.md`:

```text {file=README.md}
# Aimee

Stores notes and finds them again. It needs Python 3 and nothing else.

    mkdir notes
    python3 aimee.py add The ladder is in the shed.
    python3 aimee.py search ladder

The tests need pytest and the folder `collection`:

    python3 -m pytest
```

```console {os=all}
$ git add README.md
$ git commit -m "Add a README"
$ git log
commit 526d59d8a4953dabdc68dec297c39132c4c42a58
Author: Kim Example <kim@example.org>
Date:   Mon Dec 28 20:21:00 2026 +0000

    Add a README

commit 37d5d7ff9e5220a6b45cbb608e93a2b122a9f768
Author: Kim Example <kim@example.org>
Date:   Mon Dec 28 20:14:00 2026 +0000

    Aimee at the end of part I
```

The newest commit is at the top. If the output fills the window, Git shows it page by page. The space bar goes on, `q` leaves.

A good message says what the commit does and, if it is not obvious, why. "Changes" is the `final_v3` of messages. One commit should hold one thought, because you can only undo, find or explain as a unit what was stored as a unit.

### Look inside

The long number is the name of the commit. Seven characters are usually enough to name it. Git can show what stands behind it. `HEAD` always means the commit you are on:

```console {os=all}
$ git cat-file -p HEAD
tree e8f371853aede1ebb2477c9fe3b1b656376fc15b
parent 37d5d7ff9e5220a6b45cbb608e93a2b122a9f768
author Kim Example <kim@example.org> 1798489260 +0000
committer Kim Example <kim@example.org> 1798489260 +0000

Add a README
```

This is the whole commit, a text of a few lines. `parent` is the commit before it. `tree` is a list of all files, and each file in it has a number of its own:

```console {os=all}
$ git cat-file -p 'HEAD^{tree}'
...
100644 blob ee992e4aaca94cec30266dbfeb32d6c0b477a112	ranking.py
...
100644 blob 8a0bda89ccaccaf14718ab9f82a7deabff14795f	text.py
```

So a commit refers to a complete snapshot, and a file that has not changed is not stored a second time [4]. Changes are what Git calculates by comparing two snapshots.

Where do the numbers come from? They are the result of a cryptographic hash function, which you know from chapter @data-structures. Git calculates them from the content. That is a claim you can test. If it is true, then your `text.py`, if it is the same as ours, has the same number on your computer:

```console {os=all}
$ git hash-object text.py
8a0bda89ccaccaf14718ab9f82a7deabff14795f
```

Now the counter-check. Copy `text.py` to `copy.py` and predict its number. Then add one character to the copy and ask again. Afterwards, delete the copy.

The numbers of your *commits* differ from those in this book, because your name and your time are part of the content. So is the message. "Add a README" could say more, and as long as a commit is the last one, `--amend` replaces it:

```console {os=all}
$ git commit --amend -m "Add a README for newcomers"
[main a08fe16] Add a README for newcomers
```

No file is different, and still the number has changed from `526d59d` to `a08fe16`. Strictly speaking, this is a new commit that takes the place of the old one.

### What the numbers protect, and what they do not

The number of a commit covers its tree and its parent, and the parent covers its own parent. If somebody changes a file in an old commit, its number changes, and with it the numbers of all commits after it. Nobody can change the past without a trace, as long as you know the number of the latest commit.

A tree in which each number covers the numbers below it is called a *hash tree* or *Merkle tree*, after Ralph Merkle, who applied for a patent on it in 1979 [5]. One number at the top is enough to check any amount of data below. You will meet it again wherever many copies are to be compared quickly.

There are two limits. Git still uses SHA-1 for this, an old hash function for which attacks are known. Git has protections against those, and version 3.0 is going to use SHA-256 for new repositories [6]. And the numbers do not prove *who* made a commit. The name in it is whatever somebody typed into `git config`. For that there is the digital signature. With `git commit -S`, you sign a commit with your secret key, and others can check it with the public one [7]. The chapter ["Understanding and Using Cryptography"](https://github.com/rbe/security-book/blob/main/chapters/cryptography/content/cryptography.md) of the Security Book explains both tools.

## Branches

You have an idea. When somebody types a wrong command, Aimee answers with one long line. A short table would be kinder. But maybe it will look bad, and until it is finished, the program should go on working.

So make the attempt on a **branch**, a line of work of its own:

```console {os=all}
$ git switch -c usage
Switched to a new branch 'usage'
```

`-c` stands for create. In `aimee.py`, replace the line that begins with `USAGE`:

```python
USAGE = """Usage: python3 aimee.py [--notes FOLDER] COMMAND
  add TEXT...     store a note
  list            list all notes
  search WORD...  find notes, the best first
  words           count the most frequent words"""
```

Three quotes begin a text that goes over several lines. Before you store a change, look at it:

```console {os=all}
$ git diff
...
-USAGE = "Aimee knows these commands: [--notes FOLDER] add TEXT..., list, search WORD..., words"
+USAGE = """Usage: python3 aimee.py [--notes FOLDER] COMMAND
+  add TEXT...     store a note
+  list            list all notes
+  search WORD...  find notes, the best first
+  words           count the most frequent words"""
```

A minus marks a line that has gone, a plus one that is new. The change deserves a test, at the end of `test_aimee.py`:

```python {file=test_aimee.py}
def test_an_unknown_command_shows_the_usage(tmp_path):
    result = aimee(tmp_path, "serach", "ladder")
    assert result.returncode == 1
    assert "search WORD..." in result.stderr
```

If all tests are green, commit. With `-a`, Git takes every changed file it already knows, so you can leave out `git add`:

```console {os=all}
$ git commit -a -m "Explain every command in the usage text"
[usage 6dc7eeb] Explain every command in the usage text
 2 files changed, 11 insertions(+), 1 deletion(-)
```

Now go back to the main line. Predict what `python3 aimee.py help` will print, then run it:

```console {os=all}
$ git switch main
Switched to branch 'main'
$ python3 aimee.py help
Aimee knows these commands: [--notes FOLDER] add TEXT..., list, search WORD..., words
```

The old line is back. Git has put the files of `main` into your folder. The new ones are safe in the commit on `usage`.

What is a branch, then? Less than the name suggests. It is a name that points to one commit [8]. When you commit, the name moves on to the new commit. That is why a new branch costs nothing, and you can make one for every idea and every attempt of an AI.

## Merging and conflicts

Meanwhile, work on `main` goes on. Add an empty line and this one to the end of `README.md`:

```text {file=README.md}
Aimee is an example from the book "Art of Coding".
```

```console {os=all}
$ git commit -a -m "README: say where Aimee comes from"
$ git log --oneline --graph --all
* 6c1caf4 README: say where Aimee comes from
| * 6dc7eeb Explain every command in the usage text
|/  
* a08fe16 Add a README for newcomers
* 37d5d7f Aimee at the end of part I
```

The history has forked. A **merge** brings the two lines together again. You stand on the branch that should receive the work, and name the other one:

```console {os=all}
$ git merge usage -m "Merge the new usage text"
Merge made by the 'ort' strategy.
 aimee.py      | 6 +++++-
 test_aimee.py | 6 ++++++
 2 files changed, 11 insertions(+), 1 deletion(-)
```

Now `main` has the README line and the new usage text. The merge is a commit too, with a peculiarity: it has two parents.

![Boxes with arrows from each commit back to its parent. Before the merge, the history forks after the second commit, with one commit on main and one on usage. After the merge, a new commit on main points to both of them.](../images/commits.svg)
*Figure: Each commit points to its parent, so Git reads the history backwards. A branch is only a name with an arrow.*

You met this shape in chapter @data-structures: a graph. It has no circles, because a commit can only point to one that existed before it.

The work of `usage` is now part of `main`, so the name is no longer needed. `git branch -d usage` removes it, and the commits stay. The small `-d` is careful: it refuses to delete a branch that was not merged. `-D` deletes it all the same. Run the tests after every merge. Each branch was green, but nobody has tested the two together.

If nothing had happened on `main`, there would have been nothing to bring together. Git would only have moved the name `main` forward to the last commit of the branch. That is called a *fast-forward*.

### When both sides changed the same line

Git compares both sides with their last common commit. If only one side changed a place, that change wins. If both changed the same place in different ways, Git cannot know what you want. That is a **conflict**.

Let us cause one. The text after `add` may be left out, because Aimee asks for it then. The usage text should show this with brackets. On a new branch, change the line and commit:

```console {os=all}
$ git switch -c brackets
```

```text
  add [TEXT...]   store a note, or ask for it
```

```console {os=all}
$ git commit -a -m "Usage: the text after add may be missing"
$ git switch main
```

On `main`, somebody else has another thought about the same line (today, this is also you):

```text
  add TEXT...     store a note, with today's date if it has none
```

```console {os=all}
$ git commit -a -m "Usage: say where the date comes from"
$ git merge brackets
Auto-merging aimee.py
CONFLICT (content): Merge conflict in aimee.py
Automatic merge failed; fix conflicts and then commit the result.
```

Open `aimee.py`. Git has written both versions into it:

```text
USAGE = """Usage: python3 aimee.py [--notes FOLDER] COMMAND
<<<<<<< HEAD
  add TEXT...     store a note, with today's date if it has none
=======
  add [TEXT...]   store a note, or ask for it
>>>>>>> brackets
  list            list all notes
```

Above the line of equal signs stands what you have here, below it what comes from `brackets`. You may choose one side, the other, both, or something new. Here neither side alone is right. The brackets are correct, and so is the remark about the date. So delete the three marks and write one line that says both:

```python {file=aimee.py}
USAGE = """Usage: python3 aimee.py [--notes FOLDER] COMMAND
  add [TEXT...]   store a note, with today's date if it has none
  list            list all notes
  search WORD...  find notes, the best first
  words           count the most frequent words"""
```

Run the tests. Then `git add` tells Git that this file is settled, and a commit finishes the merge:

```console {os=all}
$ git add aimee.py
$ git commit -m "Merge the brackets, keep both texts"
[main ca84886] Merge the brackets, keep both texts
```

If you get lost on the way, `git merge --abort` takes you back to the state before the merge.

> **Careful:** The marks sit inside a text here, so Python does not mind them. With the conflict unsolved, `python3 aimee.py help` runs and prints `<<<<<<< HEAD` to the user. Search for the marks before you commit.

Conflicts grow with time. After a day, two branches rarely touch the same line. After three months, they do. So merge often.

## Undo a change

Which command undoes something depends on how far the mistake has come.

### Not committed yet

Open `ranking.py`, delete twenty lines somewhere in the middle, and save. Then:

```console {os=all}
$ git status --short
 M ranking.py
$ git restore ranking.py
$ git status --short
```

The file is as it was in the last commit. You no longer have to put a minus back from memory.

But `git restore` throws your change away for good, since Git never had it. Look at `git diff` first.

Sometimes the change is no mistake, only unfinished, and something urgent comes up. `git stash` puts it aside and gives you the state of the last commit. `git stash pop` brings it back [9]. Change any line in `ranking.py` and try it:

```console {os=all}
$ git stash
Saved working directory and index state WIP on main: ...
$ git status --short
$ git stash pop
...
$ git status --short
 M ranking.py
```

Then restore the file. The stash takes files that Git already knows, and new ones only with `-u`. Its price is that nobody remembers what lies in it. For more than an hour, a commit on a branch is the better place.

### The last commit, not shared yet

You have used `git commit --amend` already. It corrects the message, and if you `git add` a forgotten file first, it takes that along too. Once others have the commit, leave it alone. Otherwise there are two histories.

### A commit that others may have, or an older one

In `aimee.py`, change `most_common(10)` to `most_common(100)`, commit it as "Show more words", and run `python3 aimee.py --notes collection words`. It was not a good idea. All tests are green, by the way.

`git revert` makes a new commit that does the opposite of an old one:

```console {os=all}
$ git revert --no-edit HEAD
[main c8c83b2] Revert "Show more words"
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git log --oneline -3
c8c83b2 Revert "Show more words"
7051895 Show more words
ca84886 Merge the brackets, keep both texts
```

The mistake stays in the history, and so does its correction. This is safe when others work with the same history. In place of `HEAD` you can name any older commit by its number. If later commits changed the same lines, you get a conflict, and you know what to do with that. The proof that everything is as before: `git diff HEAD~2` compares with the commit two steps back and prints nothing.

### A commit that seems lost

Sooner or later a forum or an AI will advise you to type `git reset --hard`. It moves your branch to another commit and overwrites your files, without asking. Try it now, while nothing depends on it:

```console {os=all}
$ git reset --hard HEAD~2
HEAD is now at ca84886 Merge the brackets, keep both texts
```

The last two commits are gone from `git log`. But a branch is only a name, and only the name has moved. Git keeps a diary of where `HEAD` has been:

```console {os=all}
$ git reflog -3
ca84886 HEAD@{0}: reset: moving to HEAD~2
c8c83b2 HEAD@{1}: revert: Revert "Show more words"
7051895 HEAD@{2}: commit: Show more words
$ git reset --hard c8c83b2
HEAD is now at c8c83b2 Revert "Show more words"
```

There they are again. The diary is not kept forever. By default, Git may drop entries for such lost commits after 30 days [10]. It exists only on your computer, and it cannot help with changes that you never committed.

| Where is the mistake? | Command | What you should know |
|---|---|---|
| in a file, not committed | `git restore FILE` | the change is lost for good |
| nowhere, the work is only unfinished | `git stash`, later `git stash pop` | is easily forgotten |
| in the last commit, only on your computer | `git commit --amend` | makes a new commit |
| in any commit | `git revert COMMIT` | adds a commit, always safe |
| "my commits are gone" | `git reflog`, then `git reset --hard COMMIT` | overwrites changes that are not committed |

> **Remember:** Commit before every experiment, and before you let an AI touch your files. A clean `git status` is your ticket back.

## Find the guilty change with git bisect

A year has passed. Oskar uses Git now, and there is only one `raffle.py`. Two weeks before the festival, he counts: 299 tickets in the drum. Again.

But this time there is a history. Copy `history.py` from the folder `versions` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into the folder *above* `aimee`, and let it rebuild Oskar's work:

```console {os=all}
$ cd ..
$ python3 history.py
raffle: 24 commits
$ cd raffle
$ python3 -m pytest -q
4 passed in 0.01s
```

The program makes all commits with fixed names and dates. That is why these numbers are the same on your computer as in this book. It also shows how little a name in a commit proves: nobody asked Oskar.

The tests are green, so none of them knows the fault. As always, first write the test that shows it, `test_drum.py`:

```python
from raffle import tickets


def test_all_tickets_are_in_the_drum():
    assert len(tickets(1, 300)) == 300
```

It is red, with `assert 299 == 300`. Now, in which of the 24 commits did this begin? You could try them one after the other. But the history is sorted: up to some commit, all are good, and from there on, all are bad. In chapter @algorithms you searched a sorted list by halving it. `git bisect` does the same with commits [11].

Git needs one bad commit and one good one. The bad one is where you are. The function was written in the second commit, so try that one, with `git log --oneline` to find its number. We begin by hand:

```console {os=all}
$ git bisect start
$ git bisect bad
$ git bisect good b74ec47
Bisecting: 10 revisions left to test after this (roughly 4 steps)
[1b74b0ec38b7ff35bb650e6f2d8450a831d7db5a] README: the draw is at eight
$ python3 -m pytest -q test_drum.py
1 passed in 0.00s
$ git bisect good
Bisecting: 5 revisions left to test after this (roughly 3 steps)
[35cff431b21ffb0b495e910d57d757231eabbae6] Use the names of the prices
```

Git has put the state in the middle into your folder. You test it and say `good` or `bad`, and Git goes to the middle of what is left. `test_drum.py` is not part of any commit, so Git leaves it where it is.

A test already gives its answer as an exit code, so Git can ask it without you. `git bisect reset` ends the search and takes you back to `main`. Then start again, with the bad and the good commit in one line. How many tests will it take for 22 suspects?

```console {os=all}
$ git bisect reset
$ git bisect start HEAD b74ec47
$ git bisect run python3 -m pytest -q test_drum.py
...
167d5fbd11ca180bc1dacc2d099f1894f6edd0a9 is the first bad commit
commit 167d5fbd11ca180bc1dacc2d099f1894f6edd0a9
Author: Oskar <oskar@example.org>
Date:   Tue Jun 16 18:00:00 2026 +0000

    Shorten tickets()

 raffle.py | 7 +------
 1 file changed, 1 insertion(+), 6 deletions(-)
bisect found first bad commit
$ git bisect reset
```

Five tests. With a thousand commits it would be about ten. Newer versions of Git write `the first 'bad' commit`, with quotes. Now look at what happened on that day:

```console {os=all}
$ git show 167d5fb
...
 def tickets(first, last):
-    numbers = []
-    number = first
-    while number <= last:
-        numbers.append(number)
-        number += 1
-    return numbers
+    return list(range(first, last))
```

`range` stops before its end. Oskar tidied up, and the last ticket fell out. Write `last + 1`, run the tests, and commit the repair together with the new test.

The commit is small, so finding the commit meant finding the line. If Oskar had committed once a year, `bisect` would have said "it was some time last year".

`bisect run` believes the exit code: 0 means good, almost everything else means bad. If some commits cannot be tested at all, for instance because the program does not start there, your test command should end with 125. Then Git skips them [11]. Otherwise it blames a commit for a fault of another kind.

## Pull requests and code review

So far you decided alone what goes into `main`. When several people work on a program, it is usual that somebody else looks first.

For that, the repository also lies in a place that all can reach, for example on GitHub, GitLab or a server of your own. A repository in another place that yours exchanges commits with is called a **remote**. `git clone` fetches a complete copy with the whole history, `git push` sends your new commits there, and `git pull` brings those of the others to you.

### Practice without a service

A remote needs no account and no internet. A folder will do. Build Oskar's work once more, in the folder above `aimee`, and make a *bare* copy of it, one that has only the history and no files to work on:

```console {os=all}
$ python3 history.py festival
festival: 24 commits
$ git clone --bare festival festival.git
Cloning into bare repository 'festival.git'...
done.
$ cd festival
$ git remote add origin ../festival.git
$ git push -u origin main
Everything up-to-date
branch 'main' set up to track 'origin/main'.
$ cd ..
$ git clone festival.git helper
Cloning into 'helper'...
done.
```

`origin` is the usual name for the remote, and `-u` remembers that your `main` belongs to the one there. The folder `helper` now stands for the computer of a second person. Be that person: in `helper`, add the line `The drum stands next to the cake.` to the end of `README.md`, commit, and push:

```console {os=all}
$ cd helper
$ git commit -a -m "README: where the drum stands"
$ git push
...
   cd3fd45..c31ef46  main -> main
```

Now you are Oskar again, and you know nothing of this. In `festival`, change `PRIZES = 14` to 15 in `raffle.py` and commit. Will the push work?

```console {os=all}
$ cd ../festival
$ git commit -a -m "One more prize"
$ git push
To ../festival.git
 ! [rejected]        main -> main (fetch first)
...
```

Git refuses, because the remote has a commit that you do not have. Nothing gets lost without a decision.

### Both have worked: merge or rebase

`git fetch` gets the new commits and leaves your files alone. The remote's `main` appears as `origin/main`:

```console {os=all}
$ git fetch
$ git log --oneline --graph --all -3
* 2413642 One more prize
| * c31ef46 README: where the drum stands
|/  
* cd3fd45 README: thank the helpers
```

You know this fork. `git pull` would fetch and then bring the two sides together, for example with a merge. There is a second way. A **rebase** takes your commits off and makes them again on top of the others:

```console {os=all}
$ git rebase origin/main
Successfully rebased and updated refs/heads/main.
$ git log --oneline --graph --all -3
* 5a47168 One more prize
* c31ef46 README: where the drum stands
* cd3fd45 README: thank the helpers
$ git push
...
   c31ef46..5a47168  main -> main
```

The history is one straight line, easy to read and easy to search with `bisect`. The price is in the numbers. "One more prize" was `2413642` and is now `5a47168`, a new commit with another parent, as with `--amend`. If somebody had built on the old one, there would now be two of it. That gives the rule: never rebase commits that others may already have [12]. Your own, before the first push, you may.

In `helper`, `git pull` now brings Oskar's prize, as a fast-forward. The same works for Aimee, by the way: `git clone --bare aimee` with a path on another disk gives your work a second home.

### The pull request

On a service, you push your branch and then open a **pull request**: the proposal to merge this branch into another one, with a page on which others see the changes, comment on single lines and see whether the tests are green [13]. It belongs to these services and not to Git itself. GitLab calls it *merge request*.

Reading a change before it is merged is called **code review**. The reader looks for what the author can no longer see. Read "Shorten tickets()" from [the last section](#find-the-guilty-change-with-git-bisect) as a reviewer would. The message is friendly, the code is shorter, the tests are green. What would you have asked?

| Look at | For Oskar's change |
|---|---|
| Does it do what the message says, and nothing else? | shorter, yes. Different too: `<= last` has become `last` |
| The edges | what is `tickets(1, 1)`? One ticket was sold, and the list is empty |
| The tests: is there one that would have turned red? | no, they only check the first ticket |
| Can I understand it? | yes, and that makes it so convincing |

Google's published advice for reviewers names similar questions, and it reminds them that somebody has to check whether the tests would fail at all [14]. For authors, it recommends small changes with one purpose. Around 100 lines are usually fine, and 1,000 are usually too many [15]. Whoever gets a thousand lines to read finds a spelling mistake and says "looks good".

### Review without a second person

Work on a branch, and read the whole difference before you merge, best on the next day. For `usage`, it looked like this before the merge:

```console {os=all}
$ git diff --stat main...usage
 aimee.py      | 6 +++++-
 test_aimee.py | 6 ++++++
 2 files changed, 11 insertions(+), 1 deletion(-)
```

The three dots mean: everything that `usage` brings and `main` does not have. `--stat` gives the overview. Without it, you see the lines.

An AI needs exactly this treatment. It writes more in a minute than you read in an hour, and its messages are friendly too. These rules keep the upper hand on your side:

1. Commit your own work first, then give the AI a branch of its own.
2. Ask for one change at a time, and commit each one that you accept.
3. Begin with `--stat`. A file that has nothing to do with the task is the first question.
4. Look at changes in tests before you look at the program. A test may have become green because somebody made it easier.
5. Merge only what you could explain to somebody else.

A second AI may review as well. Its remarks can be useful, but its "looks good" is no proof.

### A new state that somebody else wrote

In part II, Aimee grows faster than you want to type. Many chapters give you a new state to copy from the repository of the programs, and that is a large change by somebody else. Treat it like one, in the same four steps each time:

1. Commit your own work. `git status --short` prints nothing.
2. Make a branch with the name of the chapter.
3. Copy the files of the chapter over yours.
4. Read what has changed, before you run it.

```console {os=all}
$ git status --short
$ git switch -c query-language
```

After copying:

```console {os=all}
$ git status --short
$ git diff --stat
```

The first command lists what is different, with `M` for a changed file and `??` for a new file or a whole new folder. The second says how much has changed in each. It knows nothing of new files, so you need both. Then `git diff FILE` shows the lines, and there you also see where the copy has overwritten an idea of your own. Merge the branch when the tests are green and you know what the new files are for.

## What stays out of the repository

A repository is made for being passed on, and everybody who gets it receives every state it ever had. So think before the first `git add`:

| Stays out | Why |
|---|---|
| passwords, keys, tokens | everybody with a copy can use them |
| private data, such as `notes` | you cannot take it back |
| what a program makes: `__pycache__`, finished programs | it can be made again, and causes trouble |
| large files, such as films or databases | each version stays forever, in each copy |
| other people's work | you need their permission to pass it on |

The third row is no matter of taste. Our first version of `raffle` had no `.gitignore`, and we typed `git add .` in it. After the next search, Git refused to go back to `main`, because Python had just made the files of `__pycache__` anew: "The following untracked working tree files would be overwritten by checkout".

Does it work for Aimee? Look at what another person would get. Go to the folder above `aimee`, make a clone, and look for your notes:

```console {os=all}
$ git clone aimee copy
Cloning into 'copy'...
done.
$ ls copy
```

There is `collection`, but no `notes` and no `practice`. This is also the reason why Git is no backup of your notes. They need one of their own. And a repository that lies only on this computer needs one as well. A clone on another disk contains the whole history.

`.gitignore` works only for files that Git does not know yet [3]. If one is in already, `git rm --cached FILE` takes it out of the next commit and leaves it on your disk. In the older commits, it stays.

### A key that was in Git is burnt

Play this through in `copy`, which you can delete afterwards. Make a file `service.py` with one line, and commit it:

```python
KEY = "k-7f3a-not-a-real-key"
```

You notice the mistake, write `KEY = input("Key: ")` instead, and commit again as "Remove the key". The file is clean. Is the key gone? `-S` searches for commits in which the number of places with a certain text has changed:

```console {os=all}
$ git log --oneline -S k-7f3a
76da559 Remove the key
ae822be Ask the weather service
$ git show ae822be:service.py
KEY = "k-7f3a-not-a-real-key"
```

The message even points the way. It is possible to rewrite the history, but that does not reach the copies that others already have. GitHub's manual therefore says the same as the chapter ["Scripts of Your Own That Give Nothing Away"](https://github.com/rbe/security-book/blob/main/chapters/own-scripts/content/own-scripts.md) of the Security Book: first make the key invalid where it was issued, and get a new one [16]. Tidying up comes later, if at all.

## Exercise: cause a conflict, then find a fault

You need `history.py` in the folder above `aimee`. If something goes wrong, delete the folder and build it again.

### Part A: conflict or not? (10 minutes)

Build a second copy with `python3 history.py practice-raffle`. In each case, one change is made on a branch, and one on `main` after the branch was made. Write down for each whether Git will merge by itself, and whether the result is right:

| Case | On the branch | On `main` |
|---|---|---|
| 1 | `PRIZES` becomes 15 | a new line at the end of `README.md` |
| 2 | `PRIZES` becomes 16 | `seed=2026` becomes `seed=2027` |
| 3 | `PRIZES` becomes 17 | `PRIZES` becomes 18 |
| 4 | the name `SINGLE` becomes `ONE` everywhere in `raffle.py` | above `print_winners`, a new function: `change(paid, count)` returns `paid - count * SINGLE` |

### Part B: merge (25 minutes)

Do all four, one after the other, each with a new branch from the current `main`. Solve the conflict so that 18 prizes remain. After each merge, run the tests. After the fourth, also call the new function:

```console {os=all}
$ python3 -c "import raffle; print(raffle.change(10, 2))"
```

### Part C: the price (25 minutes)

Go back to the folder `raffle`. At the counter, five tickets cost 7 euros. According to the rule, three tickets cost 5 euros and each further one 2. Write down the right price, write a test for it, and let `git bisect` find the commit. Which commit can you use as the good one, and how do you make sure? Then repair the fault.

### Part D: with an AI (10 minutes)

Show an AI the output of `git show` for the commit you found, without saying that it is faulty, and ask for a review. Does it find the fault? Does it also claim faults that are none? Check each claim with a test.

<details>
<summary>Hints for the solution</summary>

**Part A and B.** Cases 1 and 2 merge by themselves, because the changes are in different files or in distant places of one file. Case 3 is a conflict. Case 4 is the nasty one:

```console {os=all}
$ git merge --no-edit four
Auto-merging raffle.py
Merge made by the 'ort' strategy.
$ python3 -m pytest -q
4 passed in 0.01s
$ python3 -c "import raffle; print(raffle.change(10, 2))"
...
NameError: name 'SINGLE' is not defined
```

No conflict, green tests, and a broken program. Git compares lines and knows nothing of what they mean. The new function came without a test, so nobody noticed.

**Part C.** Five tickets cost 5 + 2 + 2 = 9 euros. The rule came with the commit "Three tickets for five euros". Everything before it is unsuitable as a good commit: there, five tickets cost 10 euros, or there is no price at all. Take "Test the price of three tickets", `810b8c4`. To make sure, go there with `git switch --detach 810b8c4`, run your new test, and return with `git switch main`. Then:

```console {os=all}
$ git bisect start HEAD 810b8c4
$ git bisect run python3 -m pytest -q test_five.py
...
35cff431b21ffb0b495e910d57d757231eabbae6 is the first bad commit
...
    Use the names of the prices
```

The new version adds `SINGLE` once if anything is left over, and not once for each ticket. With 3 tickets nothing is left over, so the old test stayed green. `total += count % 3 * SINGLE` without the `if` repairs it.

</details>

### How to check your solution

- `git log --oneline --graph` in `practice-raffle` shows four merges, and no file contains `<<<<<<<`.
- Your test for five tickets is green on `main`, and so are all others.
- Counter-check: `git bisect` named a commit as the first bad one. Go to the commit before it with `git switch --detach`, and run your test. It must be green there, and red one commit later.
- At the end, `git status` says `On branch main` and `nothing to commit`.

## Summary

- A commit is a snapshot of the whole folder with author, time, message and parent. Its number is calculated from all of that.
- A branch is a name that points to a commit. Use one for each attempt.
- A remote is the same repository in another place. `push` and `pull` exchange commits with it. Rebase only what nobody else has.
- A merge joins two lines of work. In a conflict, Git asks you to decide. Without a conflict, the result can still be wrong, so run the tests.
- `restore` for what is not committed, `stash` for what has to wait, `--amend` for the last commit, `revert` for everything others may have, `reflog` for what seems lost.
- `git bisect` halves the history until the guilty commit is left. It needs a test and small commits.
- Read every change before you merge it, your own and those of an AI.
- Notes, keys and generated files stay out. A key that was in once must be replaced.

On the evening of the festival, 300 tickets are in the drum. Number 300 wins nothing, as is its right.

### What you can do now

This is the end of part I. Aimee began as ten lines that wrote anything into a file. Now it reads a folder of notes, understands umlauts, finds words even with a typing mistake, puts the best hit first, survives broken files, and has tests and a history. None of it needs the internet, an account or an AI.

You can read a program and say what it will do before it runs. You know where its values live, what a data structure costs, and why C lets mistakes through that Rust refuses. You have seen the same search in several styles. And you have three questions for every piece of code, whoever wrote it: what did I expect, how do I prove it, and would I notice if it were wrong? With these, you can judge the work of an AI. In part II, it begins to write along.

### Review questions

1. You and a friend have the same `text.py`, and you both commit it. Which numbers are equal, and which differ?
2. You are on `main` and want to delete the branch `idea`, which was never merged. `git branch -d idea` refuses. You use `-D`. Are its commits gone?
3. A merge ran without a conflict. Why do you run the tests all the same?
4. When do you use `git revert`, and when `git commit --amend`?
5. A history has 500 commits between a good state and a bad one. How many tests does `git bisect` need, roughly?
6. An AI hands you one commit with 40 changed files and the message "Improvements". What do you do?
7. You committed a password an hour ago and pushed it. What comes first?

<details>
<summary>Answers</summary>

1. The number of the file is equal, because only its content counts. The numbers of the commits differ, since name and time go into them.
2. Not at once. `-D` has removed only the name. `git reflog` still shows the commits you were on, for some weeks.
3. Git compares lines. One side can rename something that the other side uses in a new place.
4. `--amend` for the last commit as long as nobody else has it. `revert` for everything older or already shared.
5. About nine, because 500 can be halved about nine times.
6. Do not merge it. Ask for separate changes, each with a purpose. If you have to read it as it is, begin with `git diff --stat` and the tests.
7. Change the password. Everything else comes afterwards, because others may have it already.

</details>

### New terms

repository, commit, branch, merge, conflict, remote, rebase, pull request, code review, version control system. Short explanations are in the glossary (chapter @glossary).

### What comes next

Search for "terrace" and you get the winter terrace too. You would like to type `terrace and not winter`, but for Aimee, "and" and "not" are only two more words that a note should contain. To understand such a request, it has to know a grammar. [The first chapter of part II](#chapter-query-language), "Parsers and interpreters: a small language of your own", builds one. Do it on a new branch.

## Sources {-}

1. Scott Chacon, Ben Straub: Pro Git, section "A Short History of Git", <https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git>
2. Scott Chacon, Ben Straub: Pro Git, section "Installing Git", <https://git-scm.com/book/en/v2/Getting-Started-Installing-Git>
3. Git documentation, "gitignore", <https://git-scm.com/docs/gitignore>
4. Scott Chacon, Ben Straub: Pro Git, section "What is Git?", <https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F>
5. Ralph C. Merkle: "Method of providing digital signatures", patent US 4309569, filed on 5 September 1979, <https://patents.google.com/patent/US4309569>
6. Git documentation, "BreakingChanges", section "Git 3.0", <https://git-scm.com/docs/BreakingChanges>
7. Scott Chacon, Ben Straub: Pro Git, section "Signing Your Work", <https://git-scm.com/book/en/v2/Git-Tools-Signing-Your-Work>
8. Scott Chacon, Ben Straub: Pro Git, section "Branches in a Nutshell", <https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell>
9. Git documentation, "git-stash", <https://git-scm.com/docs/git-stash>
10. Git documentation, "git-reflog", <https://git-scm.com/docs/git-reflog>
11. Git documentation, "git-bisect", <https://git-scm.com/docs/git-bisect>
12. Scott Chacon, Ben Straub: Pro Git, section "Rebasing", <https://git-scm.com/book/en/v2/Git-Branching-Rebasing>
13. GitHub documentation, "About pull requests", <https://docs.github.com/en/pull-requests/get-started/about-pull-requests>
14. Google Engineering Practices, "What to look for in a code review", <https://google.github.io/eng-practices/review/reviewer/looking-for.html>
15. Google Engineering Practices, "Small CLs", <https://google.github.io/eng-practices/review/developer/small-cls.html>
16. GitHub documentation, "Removing sensitive data from a repository", <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>

Oskar, the raffle and its history, Kim Example and all notes are invented.
