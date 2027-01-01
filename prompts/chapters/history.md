# How we got here: seventy years of programming in one chapter

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can judge a new way of programming by the problem it solves and the one it brings, and you can read a program that is older than you are.
- **Prerequisites:** chapters @source-to-machine and @teams. For the programs you need Python. Compilers for Fortran, COBOL and BASIC are only needed if you want to run the old programs yourself.
- **Why it matters:** Alone: you can tell a fashion from a step forward. With AI: the end of programming has been announced before.
- **Languages:** Fortran, COBOL and BASIC to read, Python to run.
- **Aimee:** not touched.
- **People:** the six programmers of ENIAC, Eckert and Mauchly, John Backus, Jean Sammet, Grace Hopper, Fernando Corbató, John Kemeny and Thomas Kurtz, Gordon Moore, Ken Thompson and Dennis Ritchie, Gary Kildall, Dan Bricklin and Bob Frankston, Richard Stallman.
- **Security Book:** none.
- **Box "Tested with":** Ubuntu 26.04 LTS, Python 3.14.4, GNU Fortran 15.2.0, GnuCOBOL 3.2.0, Bywater BASIC 2.20. Today's compilers, not the machines of the time. On 1 January 2027, the tests also passed on macOS and Windows, but not those in COBOL and BASIC, and the one in Fortran only on Windows.

## Opening scene
At a family table, an uncle advises against studying computer science, because AI will write all programs. Aunt Hedda heard the same in 1981. The end returns to both, with a box of punched cards.

## Outline and content
- The end of programming, once again
  The scene, The Last One (1981). Two questions for the whole chapter: what was scarce, and what became scarce afterwards?
- 1945: a program is a pile of cables
  ENIAC and its six programmers. The stored program as the answer.
- 1957: the machine shall write the numbers itself
  Backus, "automatic programming" and the doubts of the experts.
  - One small task in three old languages
    Fortran, COBOL with Sammet and Hopper, BASIC. The same building blocks in other clothing.
  - Where is the point?
    The form of the data is only in the program. A sensible card gives 19.3 in Fortran and 25.9 in COBOL, and Python refuses it.
- 1961: waiting is worse than calculating
  Batch processing, Corbató, Kemeny and Kurtz.
  - The card that fell on the floor
    Columns 73 to 80, `deck.py`. Box for a story from Ralf.
- 1968: the software crisis
  Garmisch, Moore, part II as an answer, Unix and C.
- 1979: a computer of one's own
  Kildall and the BIOS, Bricklin and the spreadsheet.
- 1983 to 2015: sharing and renting
  Free software, web, cloud in short, with links to their chapters. One paragraph for 2007 to 2015: iPhone, GitHub, DevOps, Docker. The pendulum.
- 2022: the scarce thing is no longer the text
  AI: what is familiar, and what is different from a compiler. Box for a story from Ralf.
- Five questions for the next revolution
  The tool to take along.
- Exercise: read old programs, judge new promises
  See below.

## Figures
- `pendulum.svg`: two levels, shared and own, with six stations. Caption: "Where the computer stands has changed several times. Each swing had good reasons, and each one paid for them with what the other side does better."

## Exercise
- Part A: read the whole COBOL program (15 minutes)
- Part B: the point (20 minutes)
- Part C: judge a promise (30 minutes)
- Part D: ask somebody (as long as they like)

## Take care
- Ralf wished for this chapter on 30 December 2026, from the list of people in the notebook.
- Two boxes `[CHECK: story from Ralf ...]` wait for Ralf's own memories. Never fill them with something invented.
- No biographies. A person comes in with a problem and its answer.
- The old programs were really run. Their output with a wrong card belongs to these compilers; do not call it the behavior of the language.
- The look back at all of part II stands at the end of the summary, because the chapter closes the part.
- @styles, @types, @first-tests and @declarative are chapters of part I.
- No prediction about the future of AI.

## New terms
punched card (Lochkarte), batch processing (Stapelverarbeitung), time sharing (Time-Sharing), software crisis (Softwarekrise), spreadsheet (Tabellenkalkulation), mainframe (Großrechner)

## Sources
- David Tebbutt: "The Last One", Personal Computer World, February 1981, <https://tebbo.com/archive/pw8102.htm>
- IEEE Spectrum: "The Women Behind ENIAC", on the research and the book by Kathy Kleiman, 2022, <https://spectrum.ieee.org/the-women-behind-eniac>
- American Physical Society, APS News: "December 1945: The ENIAC Computer Runs Its First, Top-Secret Program", December 2022, <https://aps.org/publications/apsnews/202212/history.cfm>
- Columbia University Computing History: "The ENIAC", with a memory of Franz Alt, <https://columbia.edu/cu/computinghistory/eniac.html>
- John Backus: "The History of FORTRAN I, II, and III", 1978, <https://softwarepreservation.computerhistory.org/FORTRAN/paper/p25-backus.pdf>
- IEEE Spectrum: "Jean Sammet: An Accidental Computer Programmer", <https://spectrum.ieee.org/jean-sammet-accidental-computer-programmer>
- "The Compatible Time Sharing System (1961-1973), Fiftieth Anniversary Commemorative Overview", IEEE Computer Society, 2011, <https://people.csail.mit.edu/saltzer/Multics/CTSS-Documents/CTSS_50th_anniversary_web_03.pdf>
- Dartmouth College: "BASIC Begins at Dartmouth", <https://www.dartmouth.edu/basicfifty/basic.html>
- Columbia University Computing History, page on punched cards, <https://columbia.edu/cu/computinghistory/cards.html>
- Brian Randell: "Fifty Years of Software Engineering, or The View from Garmisch", 2018, <https://arxiv.org/abs/1805.02742>
- Computer History Museum: "1965: 'Moore's Law' Predicts the Future of Integrated Circuits", <https://www.computerhistory.org/siliconengine/moores-law-predicts-the-future-of-integrated-circuits/>
- Dennis M. Ritchie: "The Development of the C Language", 1993, <https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html>
- Computer History Museum: "Fifty Years of the Personal Computer Operating System", 2024, <https://computerhistory.org/blog/fifty-years-of-the-personal-computer-oper>
- Dan Bricklin: "A Problem That Changed The World", talk at TEDxBeaconStreet, transcript, <https://singjupost.com/a-problem-that-changed-the-world-dan-bricklin-at-tedxbeaconstreet-transcript/>
- Charles Babbage Institute: Oral history 402, Dan Bricklin and Bob Frankston, 7 May 2004, <https://conservancy.umn.edu/server/api/core/bitstreams/2ddf0603-bff4-47fa-aa10-ee3bfcf9a10c/content>
- Richard Stallman: "Initial Announcement" of the GNU Project, 27 September 1983, <https://www.gnu.org/gnu/initial-announcement>
- AWS News Blog: "Eight Years (And Counting) of Cloud Computing", 2014, <https://aws.amazon.com/blogs/aws/eight-years-and-counting-of-cloud-computing>
- Apple: "Apple Reinvents the Phone with iPhone", 9 January 2007, <https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone.html>
- Chris Wanstrath: "We Launched", GitHub Blog, 10 April 2008, <https://blog.github.com/news-insights/the-library/we-launched/>
- John Willis: "The Convergence of DevOps", 30 March 2012, <https://itrevolution.com/articles/the-convergence-of-devops/>
- Docker: "Docker: Nine Years YOUNG", 2022, <https://www.docker.com/blog/docker-nine-years-young/>
