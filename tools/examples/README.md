# Art of Coding: the programs

All programs from the book "Art of Coding". Each chapter has a folder with its name. It holds what you have at the end of the chapter, so you can compare when your own version refuses to work. The text of the book shows the programs in pieces and explains them.

Most programs belong to Aimee, the memory for your notes that grows through the whole book. `collection/` holds the invented notes that the book searches.

<!-- chapters -->

## Change a chapter or a program

This repository is generated from the [repository of the book](https://github.com/rbe/software-development-book), which also holds this README and the tests. A change made here is lost with the next export, so please make it there, and report mistakes there. [Its README](https://github.com/rbe/software-development-book#change-a-chapter-or-a-program) says how.

## Run the tests

```console
$ python3 test.py                  # all chapters
$ python3 test.py first-program    # one chapter, or several
$ python3 test.py 2/4              # every fourth chapter, from the second one on
```

The tests run the programs and compare the results with the book. A chapter is skipped if you do not have its language yet, and the test names what is missing. Where your system cannot do a single step, it says "left out" and why. On Windows, write `python` for `python3`.

GitHub runs them on Linux, macOS and Windows for every pull request. [What GitHub tests](https://github.com/rbe/software-development-book#what-github-tests) and [When a job is red](https://github.com/rbe/software-development-book#when-a-job-is-red) say more.

## License

The programs are under the [MIT license](LICENSE): use them, change them, and keep the notice. The text of the book is not part of it.
