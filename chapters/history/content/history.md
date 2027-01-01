# How we got here: seventy years of programming in one chapter

**Learning goal:** After this chapter you can judge a new way of programming by the problem it solves and the one it brings, and you can read a program that is older than you are.

**Prerequisites:** chapters @source-to-machine and @teams. For the programs you need Python. Compilers for Fortran, COBOL and BASIC are only needed if you want to run the old programs yourself.

> **Tested with:** The programs were run on Ubuntu 26.04 LTS with Python 3.14.4, GNU Fortran 15.2.0, GnuCOBOL 3.2.0 and Bywater BASIC 2.20. These are today's compilers for old languages, and not the machines of their time. On 1 January 2027, the programs also passed their tests on macOS and Windows, but not those in COBOL and BASIC, and the one in Fortran only on Windows. Nobody has followed the steps there by hand. State: December 2026.

## The end of programming, once again

It is Sunday, and there is cake. Milan is about to finish school and wants to study computer science. "Don't," says an uncle. "In two years, AI writes all the programs. Nobody will need that anymore."

Aunt Hedda, who has retired from writing programs for an insurance company, puts down the fork. "That is what they told me too," says Hedda. "In 1981."

The year is right. In 1981, a British company sold a program called *The Last One*. The user chose from menus what they needed, and out came a finished program in BASIC. The name was meant seriously. A magazine introduced it as a program that "could become the last one ever written by a human being" [1]. Some more have been written since.

Does that prove the uncle wrong? No. A promise that failed once can come true the next time. But whoever knows a few of the old promises can ask better questions than "Will it happen?" Each step in the history of programming took away one real difficulty, and each time another one came to light behind it. This chapter goes through the steps with two questions: **what was scarce, and what became scarce afterwards?**

It is short and leaves out a lot. Many people have their place in other chapters, where their ideas are explained: Ada Lovelace in @building-blocks, Konrad Zuse in @numbers-and-text, John von Neumann and Grace Hopper in @source-to-machine.

## 1945: a program is a pile of cables

ENIAC stood in Philadelphia, one of the first electronic computers that could solve different kinds of problems. J. Presper Eckert and John Mauchly built it with their team. For the programs, the army had chosen six women who had calculated the paths of shells by hand until then: Kathleen Antonelli, Jean Bartik, Betty Holberton, Marlyn Meltzer, Frances Spence and Ruth Teitelbaum [2][3].

There was no language, and at first they were not even allowed to see the machine. They worked out from its diagrams how it functioned [3]. To program meant to take a calculation apart into small steps and to plug those steps together with cables and switches. Franz Alt, who worked with the machine, remembered that wiring one problem took several days, and checking it took many more [4]. Then it calculated the path of a shell far faster than the people who had needed up to 40 hours for one by hand [3].

On 10 December 1945, the first real calculation ran [3]. The programmers were forgotten for decades. The research of Kathy Kleiman brought their names back [2].

**Scarce:** everything, but above all the time to set up the machine. **The answer** came from the design that carries von Neumann's name (chapter @source-to-machine): put the program into the memory, as numbers. Then a new program is loaded and no longer plugged in. **Scarce afterwards:** people who can write a program as numbers without a mistake.

## 1957: the machine shall write the numbers itself

In the early 1950s, a computer cost a fortune, and according to John Backus of IBM, the programmers around it cost at least as much. A quarter to a half of the computer's time went into the search for errors [5]. Backus suggested to let the computer do the translation: you write a formula, and a program turns it into machine instructions. They called it "automatic programming".

The experts did not believe in it. Earlier systems of that kind had made programs slow, and so programmers were convinced, Backus wrote later, "that efficient programming was something that could not be automated" [5]. That is why the group cared less about the language than about the quality of the machine code. In April 1957, **Fortran** was delivered. Its programs were fast enough to end the argument.

Compare that with today's discussion about AI and code. The sentence "a machine will never write it as well as I do" was wrong then. And "now we need no programmers" was wrong too. There were soon far more of them, because many more problems were suddenly worth a program.

### One small task in three old languages

Five temperatures have been measured, and the average is wanted. First Fortran, in the manner of the 1960s. Read it like an unknown language in chapter @reading-code. What do you recognize?

```fortran {file=mean.f}
      DO 10 I = 1, 5                                                    00000050
      READ (5, 20) T                                                    00000060
   10 SUM = SUM + T                                                     00000070
      WRITE (6, 30) SUM / 5.0                                           00000080
   20 FORMAT (F3.1)                                                     00000090
```

`DO 10 I = 1, 5` is a loop: repeat everything up to the line with the number 10, with `I` from 1 to 5. `READ (5, 20)` reads from device 5, the card reader, in the form that line 20 describes. `F3.1` means: three characters, and the last one stands behind the decimal point.

Why does each line begin with six empty places? Because a line was a **punched card**, with 80 columns. Columns 1 to 5 belonged to the numbers of the lines, column 6 to continuations, and the statement began in column 7. After column 72, the compiler stopped reading, and what the numbers on the right are for comes later in this chapter. The language has the shape of the cardboard on which it was written.

Two years after Fortran, companies and the American Department of Defense wanted a common language for business, which should not depend on one maker's machine. A committee worked it out in 1959. Jean Sammet led the group that wrote the statements, and a good part came from FLOW-MATIC, a language by Grace Hopper [6]. The result is called **COBOL**, and it reads like English:

```cobol {file=mean.cob}
           OPEN INPUT CARDS.
           PERFORM ADD-CARD 5 TIMES.
           CLOSE CARDS.
           DIVIDE TOTAL BY 5 GIVING AVERAGE-OUT.
           DISPLAY "AVERAGE " AVERAGE-OUT.
           STOP RUN.
       ADD-CARD.
           READ CARDS.
           ADD TEMPERATURE TO TOTAL.
```

You could follow that without a course, and that was the intention. The real strength lies further up in the program, where the data is described:

```cobol {file=mean.cob}
       01  CARD.
           05  TEMPERATURE   PICTURE 99V9.
```

A *picture* shows what a value looks like: two digits, then a decimal point that is only thought (`V`), then one more digit. Decimal numbers are calculated as decimals, without the rounding of chapter @numbers-and-text. For money that is exactly right, and it is one reason why COBOL programs are still running at banks and insurance companies.

The third language belongs to [the next section](#waiting-is-worse-than-calculating), but the task is the same:

```basic {file=mean.bas}
20 FOR I = 1 TO 5
30 READ T
40 LET S = S + T
50 NEXT I
60 PRINT "AVERAGE"; S / 5
```

All three print 19.4. You needed no new idea to read them: a loop, a variable that collects, a division. Chapter @building-blocks had all of it. What changes from decade to decade is the clothing.

### Where is the point?

Look at the cards themselves. What does the second one say, 190 degrees?

```console {os=all}
$ cat cards.txt
185
190
215
200
180
```

A column on a card was too precious for a point. So the point stands nowhere in the data. It stands in the program: `F3.1` in Fortran, `99V9` in COBOL. In Python you have to put it in by hand:

```python {file=mean.py}
numbers = [int(line) / 10 for line in Path("cards.txt").read_text().split()]
```

Now somebody writes the third card in a sensible way, `21.5` instead of `215`. What do the three programs say? Think before you read on.

Python stops, because `21.5` is no whole number. Our Fortran program takes only the first three characters, `21.`, and says 19.3. Our COBOL program says 25.9. No error, no warning. An average of 25.9 from five numbers that are all below 22.

You know this fault from chapter @files-and-errors: the rule for the data was only in the program, and the data did not keep to it. Interfaces with a field `temperature` whose unit is written nowhere have it to this day. The scarcity of columns is gone. The mistake has stayed.

## 1961: waiting is worse than calculating

Computers were now fast, and there were few of them. So nobody sat in front of one. You handed in your pile of cards at a counter, and the operators ran one pile after the other. This is called **batch processing**. You fetched your printout from a pigeonhole, often only a day later [7]. If a comma was missing, you found out then.

It used the machine well and the people badly. Fernando Corbató's group at MIT turned that around in November 1961: a computer that gives each of several users a small piece of time, one after the other, so quickly that everybody thinks they have it alone [7]. **Time sharing** is what chapter @operating-system showed you with processes, and Corbató's system also brought passwords for its users, and mail between them. In 1966, a mix-up of two files showed all the passwords to everybody who logged in [7]. That is a tradition too.

At Dartmouth College, John Kemeny and Thomas Kurtz went one step further. All students should be able to use a computer, and not only those of mathematics. For that they built a time-sharing system together with their students, and a language that can be learned in hours. On 1 May 1964, at four in the morning, Kemeny and a student typed `RUN` at two terminals at the same moment, and both got the right answer [8]. The language was called **BASIC**, and many people of the next generation wrote their first line in it.

**Scarce:** the time of the machine at first, then the time of people. **The gain:** you try something and see at once what happens. Every chapter of this book lives on that. **Scarce afterwards:** an overview. Programs grew faster than the ability to understand them.

### The card that fell on the floor

One detail for everybody who thinks version control is a nuisance. A program was a pile of a few hundred cards. Now and then somebody stumbled. That is what columns 73 to 80 were for, which no compiler read: there stood a number on each card, and a machine could sort the pile again [9]. In our program, the numbers go up in steps of ten, so that a new card would fit between two others.

`deck.py` lets the Fortran program fall:

```python {file=deck.py}
sorted_again = sorted(fallen, key=lambda card: card[72:80])
print("sorted, and as before:", sorted_again == cards)
```

```console {os=all}
$ python3 deck.py
picked up from the floor:
         REAL T, SUM
         WRITE (6, 30) SUM / 5.0
         DO 10 I = 1, 5
      10 SUM = SUM + T
sorted, and as before: True
```

[CHECK: story from Ralf about the first computer or the first years: what did it take to try out a changed line?]

## 1968: the software crisis

In October 1968, experts from universities, companies and the military met in Garmisch in Bavaria, invited by NATO. Large programs came late, cost more than planned, and were full of errors. Some at the meeting spoke of a **software crisis**. The title of the conference was a provocation: *software engineering*. Programs should be built like bridges, with methods that can be relied on, and nobody could say that they already were [10].

The hardware made it worse by getting better. In 1965, Gordon Moore had looked at the number of components on a chip and expected it to double every year. In 1975, Moore corrected that to every two years [11]. Calculate it: twenty doublings in forty years make a factor of about one million. Every barrier that forced people to write small programs fell away.

Much of this book is an answer to 1968. In part I, these were the types in chapter @types, structured programming in @styles and the tests in @first-tests, and in part II, information hiding in @design. All these are ways to understand a program in pieces, because nobody can hold the whole in their head any longer. None of them ended the crisis. They moved the limit upwards, and the programs grew after it.

Another answer was smaller. At Bell Labs, Ken Thompson wrote the first Unix for a machine with 8K words of memory, and Dennis Ritchie made the language C for it. In the summer of 1973, the core of Unix was rewritten in C [12]. That later made it possible to move the system to other machines, and today it runs in nearly every phone and server, in one descendant or another. "C is quirky, flawed, and an enormous success," Ritchie wrote [12]. The flaws are in chapter @memory.

## 1979: a computer of one's own

Then computers became so cheap that one person could own one. For the small machines Gary Kildall wrote the operating system CP/M, and separated the part that depends on the hardware from the rest. That part was called BIOS. A program could now run on computers of many makers without a change [13]. You know the idea as *ports and adapters* from chapter @architecture.

Why would somebody who is no hobbyist buy such a thing? Dan Bricklin studied at Harvard Business School, where the numbers of a case were written on large blackboards. One mistake at the beginning, and all numbers behind it were wrong. Bricklin imagined a magic blackboard: change one number, and the others follow [14]. Together with Bob Frankston, Bricklin built it. *VisiCalc* appeared in 1979 and cost 100 dollars. People "walked in to buy a VisiCalc machine", Bricklin remembers, and so they bought the computer as well [15].

The **spreadsheet** is a programming language, and probably the one with the most users. It is declarative (chapter @declarative): you write down how the cells depend on each other, and not in which order to calculate. Its users would be surprised to hear that they program. If you look for an example of programming without programmers that has worked, here it is. Those who wrote programs for a living did not lose their work to it. They got new work from it, often in the form of a table with 40 sheets that nobody understands any longer.

**Scarce:** computers. **Scarce afterwards:** connection and order. Everybody had their own data on their own floppy disk, in a version of their own.

## 1983 to 2015: sharing and renting

The next steps are close to what you use every day, and most of them have their own chapter. In short:

- **Free software.** On 27 September 1983, Richard Stallman announced a free Unix called GNU. "I consider that the golden rule requires that if I like a program I must share it with other people who like it" [16]. Chapter @other-peoples-code shows what grew from it. **Scarce before:** good building blocks. **Scarce afterwards:** the time to check them, and people who look after them.
- **The web.** Tim Berners-Lee connected documents across all computers (chapter @networking). Programs no longer had to be installed. Suddenly every program was reachable for everybody, attackers included.
- **The cloud.** On 14 March 2006, Amazon opened a storage service that anybody could rent by the amount they used [17], and computers followed the same way. Nobody has to buy a server in order to try an idea. **Scarce afterwards:** an overview of the bill, and independence from the landlord. Part III deals with both.

Then several things came together within a few years. In January 2007, Apple showed the iPhone [18], and soon many people carried a computer in their pocket that was never switched off and expected an answer from a server at any time. In April 2008, GitHub opened to everybody [19], and changing somebody else's program became a matter of a pull request. Whoever has users day and night cannot wait half a year for the next version, but the people who wrote the programs and the people who kept them running worked in separate departments, with opposite aims: change something, and change nothing. In 2009, John Allspaw spoke at a conference about "10+ Deploys Per Day", and at the end of the year Patrick Debois brought both sides together in Ghent under a name that stayed: *DevOps* [20]. What was missing was a common form for handing over a program. On 15 March 2013, Solomon Hykes showed Docker on a stage, with the remark that "shipping to the server is hard" [21]. A container holds the program and everything it needs, and it runs on the laptop as it does in the data center (chapter @containers, and @delivery for the way there). **Scarce before:** the courage to deliver often. **Scarce afterwards:** somebody who understands how the many small parts play together, and a night without an alarm (chapter @operations).

Do you notice something? The computer of 1961 stood far away, and many shared it. That of 1979 stood on your own desk. The one in the cloud stands far away again, and many share it. And a language model that runs on your own laptop, as in chapter @understanding-ai, is the way back to the desk.

![A line that swings between two levels. Below, shared and far away: batch processing in the 1950s, 1961 time sharing, 2006 cloud, 2022 rented AI. Above, your own and close by: 1979 personal computer, and the AI on your own laptop.](../images/pendulum.svg)
*Figure: Where the computer stands has changed several times. Each swing had good reasons, and each one paid for them with what the other side does better.*

A **mainframe** is not old-fashioned and a cloud is not modern. Both share an expensive thing among many. Your own machine gives you control and leaves you alone with the work. If you know this trade, you do not have to follow the fashion. You ask what matters in your case.

## 2022: the scarce thing is no longer the text

With AI, writing the text of a program has become cheap. You have seen it since part I of this book. After seventy years, the pattern is familiar: a difficulty that filled working days disappears, the experts say it cannot be done well, others say that nobody will be needed, and the number of programs goes up.

What is scarce afterwards? Look at what this book spends its pages on. To know what is wanted (chapter @scoping). To cut a problem into pieces that can be understood (chapter @design). To check whether something is right, when it came into being faster than you can read (chapter @coding-with-ai). And to be responsible for it.

There is also an honest difference. Fortran's compiler translated the same text into the same program each time, and you could rely on it without looking. A language model does not do that. It takes over more, and you have to look. Whether that remains so, this book cannot tell you. Whoever says they know has probably got something to sell.

[CHECK: story from Ralf about 40 years of programming: which promise came true, and what has never changed?]

## Five questions for the next revolution

There will be another one. Take these five questions with you:

1. **What was scarce until now?** If nobody can name it, it is a solution looking for a problem.
2. **Is that my difficulty?** Time sharing did not help anybody who had a computer of their own.
3. **What gets scarce afterwards?** Checking, overview, independence, money? Who has to provide it?
4. **What did people do before, and what did they know?** The old solution often contains a warning, like the numbers on the cards.
5. **How do I get out again?** Which of my data and programs still work without the new thing?

> **Remember:** Do not ask whether something is new. Ask which difficulty it takes away, and which one stands behind it.

## Exercise: read old programs, judge new promises

### Part A: read the whole COBOL program (15 minutes)

Open `mean.cob` in the folder `history` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). Which four large parts does it have, and what is the job of each? Where would you find out what the data looks like, and where in a Python program?

### Part B: the point (20 minutes)

Change the third card to `21.5` and start `mean.py`. Then change the program so that it accepts both ways of writing, and refuses everything that cannot be a room temperature. What does it say about the card `2l5`, with a small L?

### Part C: judge a promise (30 minutes)

Choose a technology that somebody praises to you at the moment. Answer the five questions about it, with one sentence each. Then ask an AI to argue against your answers.

### Part D: ask somebody (as long as they like)

Find somebody who programmed before the year 2000. Ask two things: what took most of your time then? And what do you miss? Write down half a page.

<details>
<summary>Hints for the solution</summary>

**Part A.** `IDENTIFICATION` says what the program is called, `ENVIRONMENT` which files and devices it uses, `DATA` what the data looks like, and `PROCEDURE` what is done. In Python, the form of the data is often written nowhere. You find it in the line that takes it apart. With a data class or type hints (chapter @types) you have a `DATA DIVISION` again.

**Part B.** If a point is in the text, use `float(text)`, otherwise `int(text) / 10`. Then check, for example, `if not 5 <= value <= 40`. The card `2l5` raises a `ValueError`. Do not catch it silently. Say which card it was.

**Part C.** Question 3 is the hardest, because advertising never answers it. Look for reports by people who have used the thing for more than a year.

</details>

### How to check your solution

- You can explain each line of the three old programs that this chapter shows.
- Your `mean.py` prints 19.4 for both ways of writing, and stops with a clear message at `2l5`. The counter-check: put in 215 degrees, written as `2150`. It must be refused as well.
- For your technology, you have named one thing that becomes scarce. If you found only advantages, ask somebody who sells the competing product.

## Summary

- Each step took away a real difficulty and brought another to light. First, setting up was scarce, then the machine's time, then an overview, and today the certainty that something is right.
- Fortran, COBOL and BASIC consist of the same building blocks as Python. If you know the ideas, you can read languages that are older than you.
- Old forms tell of old scarcity: 80 columns, a point that is only thought, numbers for cards that fall down.
- The computer moves back and forth between "shared and far away" and "my own and close by". Both sides have reasons.
- The end of programming has been announced several times. What ended each time was one kind of work.
- Five questions help with the next promise. The most important is what will be scarce afterwards.

Milan is going to study computer science. Aunt Hedda has sent along a box for the start, with 400 punched cards, neatly held together by a rubber band. "Don't drop it," said the note. Nobody had numbered them.

This closes part II. It began with a small language for queries. Since then, Aimee has become a service with a database, a page and a login. It takes in calendars and PDF files, keeps two devices alike over a bad line, and shows each person only their own notes. You have taken it apart and put it together again without anybody noticing outside. You have looked for its faults with a debugger, a damaged connection and a second user, and you have proved a few lines, with a pencil and with a machine. What you can do now matters more than Aimee: you can look at a program, your own, a colleague's or a generated one, and say how you would find out whether it is right.

### Review questions

1. What did the experts of 1954 have against Fortran's idea, and what convinced them?
2. Why does a Fortran line from the 1960s begin in column 7?
3. Our COBOL program printed 25.9 for a sensible card. Which rule from earlier chapters would have prevented that?
4. What do time sharing and the cloud have in common?
5. Why did better hardware make the software crisis worse?
6. A company promises: "With our tool, you need no developers." Which question do you ask first?

<details>
<summary>Answers</summary>

1. They held it impossible that a machine writes fast programs, because earlier systems had not. The speed of the finished programs convinced them.
2. Columns 1 to 5 were for the number of the statement and column 6 for the mark of a continued line. The language followed the punched card.
3. Check data at the border before you calculate with it, and write down the form of the data where both sides can see it.
4. Many share an expensive machine that stands somewhere else, and each has the feeling of having it alone.
5. It removed the limits that had kept programs small. The programs grew, and the ability to understand them did not.
6. What becomes scarce afterwards? Who finds out what is wanted, checks the result, and answers for it when it is wrong?

</details>

### New terms

punched card, batch processing, time sharing, software crisis, spreadsheet, mainframe. Short explanations are in the glossary (chapter @glossary).

### What comes next

Whether anybody needs your program is another question, and part II has hardly asked it. Part III is about speed: AI, the cloud, and ideas that reach their users within days. Chapter @scoping begins without a line of code, with the question what you can leave out.

## Sources {-}

1. David Tebbutt: "The Last One", Personal Computer World, February 1981, <https://tebbo.com/archive/pw8102.htm>
2. IEEE Spectrum: "The Women Behind ENIAC", on the research and the book by Kathy Kleiman, 2022, <https://spectrum.ieee.org/the-women-behind-eniac>
3. American Physical Society, APS News: "December 1945: The ENIAC Computer Runs Its First, Top-Secret Program", December 2022, <https://aps.org/publications/apsnews/202212/history.cfm>
4. Columbia University Computing History: "The ENIAC", with a memory of Franz Alt, <https://columbia.edu/cu/computinghistory/eniac.html>
5. John Backus: "The History of FORTRAN I, II, and III", 1978, <https://softwarepreservation.computerhistory.org/FORTRAN/paper/p25-backus.pdf>
6. IEEE Spectrum: "Jean Sammet: An Accidental Computer Programmer", <https://spectrum.ieee.org/jean-sammet-accidental-computer-programmer>
7. "The Compatible Time Sharing System (1961-1973), Fiftieth Anniversary Commemorative Overview", IEEE Computer Society, 2011, <https://people.csail.mit.edu/saltzer/Multics/CTSS-Documents/CTSS_50th_anniversary_web_03.pdf>
8. Dartmouth College: "BASIC Begins at Dartmouth", <https://www.dartmouth.edu/basicfifty/basic.html>
9. Columbia University Computing History, page on punched cards, <https://columbia.edu/cu/computinghistory/cards.html>
10. Brian Randell: "Fifty Years of Software Engineering, or The View from Garmisch", 2018, <https://arxiv.org/abs/1805.02742>
11. Computer History Museum: "1965: 'Moore's Law' Predicts the Future of Integrated Circuits", <https://www.computerhistory.org/siliconengine/moores-law-predicts-the-future-of-integrated-circuits/>
12. Dennis M. Ritchie: "The Development of the C Language", 1993, <https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html>
13. Computer History Museum: "Fifty Years of the Personal Computer Operating System", 2024, <https://computerhistory.org/blog/fifty-years-of-the-personal-computer-oper>
14. Dan Bricklin: "A Problem That Changed The World", talk at TEDxBeaconStreet, transcript, <https://singjupost.com/a-problem-that-changed-the-world-dan-bricklin-at-tedxbeaconstreet-transcript/>
15. Charles Babbage Institute: Oral history 402, Dan Bricklin and Bob Frankston, 7 May 2004, <https://conservancy.umn.edu/server/api/core/bitstreams/2ddf0603-bff4-47fa-aa10-ee3bfcf9a10c/content>
16. Richard Stallman: "Initial Announcement" of the GNU Project, 27 September 1983, <https://www.gnu.org/gnu/initial-announcement>
17. AWS News Blog: "Eight Years (And Counting) of Cloud Computing", 2014, <https://aws.amazon.com/blogs/aws/eight-years-and-counting-of-cloud-computing>
18. Apple: "Apple Reinvents the Phone with iPhone", 9 January 2007, <https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone.html>
19. Chris Wanstrath: "We Launched", GitHub Blog, 10 April 2008, <https://blog.github.com/news-insights/the-library/we-launched/>
20. John Willis: "The Convergence of DevOps", 30 March 2012, <https://itrevolution.com/articles/the-convergence-of-devops/>
21. Docker: "Docker: Nine Years YOUNG", 2022, <https://www.docker.com/blog/docker-nine-years-young/>

Milan, the uncle, Aunt Hedda and her box of cards are invented.
