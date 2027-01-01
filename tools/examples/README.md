# Art of Coding: the programs

All programs from the book "Art of Coding". Each chapter has a folder with its name. It holds what you have at the end of the chapter, so you can compare when your own version refuses to work. The text of the book shows the programs in pieces and explains them.

Most programs belong to Aimee, the memory for your notes that grows through the whole book. `collection/` holds the invented notes that the book searches.

<!-- chapters -->

## Test them

`python3 test.py` runs the programs of all chapters and compares the results with the book. `python3 test.py first-program` tests one chapter. A chapter is skipped if you do not have its language yet. `python3 test.py 2/4` runs every fourth chapter, from the second one on.

GitHub runs the tests on Linux, macOS and Windows after every change. `systems.py` holds what differs between the three. Only the chapters on containers and running them (`containers`, `cloud`, `delivery`, `operations`) need Linux. On Windows they are tested in Ubuntu under WSL, the Linux inside Windows, and on macOS they are not tested. Where a system cannot do a single step, the test says "left out" and why.

The programs come from the repository of the book. To change one, change it there.

## License

The programs are under the [MIT license](LICENSE): use them, change them, and keep the notice. The text of the book is not part of it.
