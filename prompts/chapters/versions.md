# Git: keeping versions

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can work with Git, undo a mistake and find the change that introduced it.
- **Prerequisites:** chapter @first-tests, and your folder `aimee` as that chapter left it, with all tests green.
- **Why it matters:** Alone: you can try anything and always get back. With AI: small commits make every change by an AI visible and reversible.
- **Languages:** none leads, because Git treats all languages alike. The examples are in Python.
- **Aimee:** before: the modules and tests from the chapter on testing. After: the same, in a Git repository, with `.gitignore`, `README.md`, `test_more.py`, a usage text with one line per command, and a test for it.
- **People:** Ralph Merkle.
- **Security Book:** `cryptography`: hash function and digital signature, both of which are inside commits, in the section on commits. `own-scripts`: a secret that was in Git once is burnt, in the section on what stays out.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS with Git 2.53.0, Python 3.14.4 and pytest 9.0.2. Nothing was sent to GitHub. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Oskar has five copies of the raffle program and ten minutes left. The section on `git bisect` and the summary return to the raffle.

## Outline and content
- final_v3_really_final: why you need versions
  What copies with new names lack. Git, 2005, Linus Torvalds and the Linux developers. Install, name and e-mail address.
  - Install Git and introduce yourself
- Commits: what they really are
  `.gitignore` comes before the first `git add`. Commit, message, staging area. The inside of a commit: tree, parent, author. The number comes from the content: `text.py` has the same number for every reader. `--amend` changes the number. SHA-1, SHA-256, signature.
  - The second commit
  - Look inside
  - What the numbers protect, and what they do not
- Branches
  A new usage text on a branch. A branch is a name that points to a commit.
- Merging and conflicts
  A merge without a conflict and the figure. Then two changes of the same line, and a solution that neither side had.
  - When both sides changed the same line
- Undo a change
  `restore`, `stash` for unfinished work, `--amend`, `revert`, `reflog`, by how far the mistake has come.
  - Not committed yet
  - The last commit, not shared yet
  - A commit that others may have, or an older one
  - A commit that seems lost
- Find the guilty change with git bisect
  Oskar's history from `history.py`. First by hand, then with `git bisect run`.
- Pull requests and code review
  What the services add to Git. Oskar's commit through the eyes of a reviewer. Review alone, and of the work of an AI.
  - Practice without a service
    A bare copy as the remote, a second clone, a refused push.
  - Both have worked: merge or rebase
    `fetch`, `rebase origin/main`, a new number, and the rule never to rebase what others may have.
  - The pull request
  - Review without a second person
  - A new state that somebody else wrote
    The habit for part II: commit, branch, copy, `git status --short` and `git diff --stat`.
- What stays out of the repository
  A table with reasons, a clone as the proof, a key that stays in the history.
  - A key that was in Git is burnt
- Exercise: cause a conflict, then find a fault

## Figures
- `commits.svg`: the history of Aimee before and after a merge, with arrows to the parents and the names of the branches. Caption: "Each commit points to its parent, so Git reads the history backwards. A branch is only a name with an arrow."

## Exercise
- Part A: conflict or not? Predict four cases (10 minutes)
- Part B: merge (25 minutes)
- Part C: the price, with `git bisect` (25 minutes)
- Part D: a review by an AI (10 minutes)

## Take care
- `history.py` sets names, dates, line ends and SHA-1 itself, so its commit ids are the same everywhere and stand in the text. If a commit in it changes, all ids after it change: correct the text and `test.py`.
- The ids of the commits in `aimee` differ for every reader. The id of `text.py` does not, as long as the file stays as it is.
- `__pycache__` in a repository stops `git bisect reset`, so `raffle` begins with a `.gitignore`.
- Case 4 of the exercise merges without a conflict, the tests stay green, and the program is broken.
- No nested `.git` in the repository of the book.
- `git diff --stat` does not list new files. Show `git status --short` beside it.
- `festival` comes from `history.py`, so `cd3fd45` is the same for everybody. The ids of the two commits after it are not.

## New terms
version control system (Versionsverwaltung), repository (Repository), commit (Commit), branch (Zweig), merge (Zusammenführung), conflict (Konflikt), remote (Entferntes Repository), rebase (Rebase), pull request (Pull Request), code review (Codedurchsicht)

## Sources
- Scott Chacon, Ben Straub: Pro Git, section "A Short History of Git", <https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git>
- Scott Chacon, Ben Straub: Pro Git, section "Installing Git", <https://git-scm.com/book/en/v2/Getting-Started-Installing-Git>
- Git documentation, "gitignore", <https://git-scm.com/docs/gitignore>
- Scott Chacon, Ben Straub: Pro Git, section "What is Git?", <https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F>
- Ralph C. Merkle: "Method of providing digital signatures", patent US 4309569, filed on 5 September 1979, <https://patents.google.com/patent/US4309569>
- Git documentation, "BreakingChanges", section "Git 3.0", <https://git-scm.com/docs/BreakingChanges>
- Scott Chacon, Ben Straub: Pro Git, section "Signing Your Work", <https://git-scm.com/book/en/v2/Git-Tools-Signing-Your-Work>
- Scott Chacon, Ben Straub: Pro Git, section "Branches in a Nutshell", <https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell>
- Git documentation, "git-stash", <https://git-scm.com/docs/git-stash>
- Git documentation, "git-reflog", <https://git-scm.com/docs/git-reflog>
- Git documentation, "git-bisect", <https://git-scm.com/docs/git-bisect>
- Scott Chacon, Ben Straub: Pro Git, section "Rebasing", <https://git-scm.com/book/en/v2/Git-Branching-Rebasing>
- GitHub documentation, "About pull requests", <https://docs.github.com/en/pull-requests/get-started/about-pull-requests>
- Google Engineering Practices, "What to look for in a code review", <https://google.github.io/eng-practices/review/reviewer/looking-for.html>
- Google Engineering Practices, "Small CLs", <https://google.github.io/eng-practices/review/developer/small-cls.html>
- GitHub documentation, "Removing sensitive data from a repository", <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>
