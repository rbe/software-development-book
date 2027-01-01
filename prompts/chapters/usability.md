# Usability: programs people understand

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can find the places where people fail with your program, explain why, and repair them, and you have watched somebody use it.
- **Prerequisites:** chapters @web-application, @login and @information. Part A and part B of the exercise use Aimee as it stands after chapter @login. You need Python and a browser, and three people who have half an hour for you.
- **Why it matters:** Alone: you know where everything is and cannot judge your own program. With AI: it builds pages like a thousand others.
- **Languages:** JavaScript in the browser, Python for the calculations.
- **Aimee:** unchanged. The exercise watches people use the search page.
- **People:** Donald Norman, Ivan Sutherland, Douglas Engelbart and Bill English, Larry Tesler, Jef Raskin, T. V. Raman, Card, Moran and Newell, Paul Fitts, Jakob Nielsen, Laura Faulkner.
- **Security Book:** `urgent-mail`: a confirmation that names the amount is read, and it stops a fraud; in "Undo is better than".
- **Box "Tested with":** Python 3.14.4 on Ubuntu 26.04 LTS, the pages in Chromium with a program that clicks. Nobody was watched for the chapter. Not tried out: other browsers. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Ines wrote a list of allergies for the kitchen of a nursery. The cook wants to empty the search field, presses "Clear", and 41 children are gone. The summary returns to it.

## Outline and content
- The wrong button: whose fault is it?
  The scene, Norman, the definition of ISO 9241-11.
- What people see, and what they think it does
  Two gulfs, the figure. Signifier, feedback, mental model.
- From typing to pointing: Sketchpad and the mouse
  Sutherland 1963, Engelbart and English, the demonstration of 1968. The price of direct manipulation.
- Modes: the same key, another effect
  Tesler and Sylvia Adams. Three habits.
- Undo is better than "Are you sure?"
  Raskin. `undo.js` with a list that is never changed. Where the question has its place.
- How fast is fast enough?
  0.1, 1 and 10 seconds.
- Count before you build: keystrokes and targets
  `strokes.py`, three ways to search. The error of the model.
  - Large and near: Fitts's law
    `pointing.html` measures the reader. The link to Shannon.
- Words on the screen
  A table of messages. What the user typed stays.
  - Speak the content, not the screen
    Raman and Emacspeak.
- Watch somebody: the usability test
  Six rules. `five.py`: the famous 85 percent depend on an assumption.
  - Can an AI do that?
    A list of candidates and texts to choose from, no replacement.
- Exercise: watch three people
  See below.

## Figures
- `gulfs.svg`: person, program and the two ways between them. Caption: "Most trouble with programs is on one of these two arrows. Ask which one before you repair anything."

## Exercise
- Part A: your own guesses (15 minutes)
- Part B: watch (60 to 90 minutes)
- Part C: compare and repair (30 minutes)
- Part D: the cursor (15 minutes)

## Take care
- Ralf wished for this chapter on 30 December 2026, from the list of people in the notebook.
- Accessibility stays in @web-application. This chapter points to it.
- Aimee gets its undo in @design-patterns, not here.
- Do not print times for hitting a target that no person has measured.
- "Five users find 85 percent" always stands with its assumption and with Faulkner's numbers.

## New terms
usability (Gebrauchstauglichkeit), signifier (Signifikator), feedback (Rückmeldung), mental model (Mentales Modell), direct manipulation (Direkte Manipulation), mode (Modus), Fitts's law (Fitts' Gesetz), error message (Fehlermeldung), usability test (Usability-Test)

## Sources
- Don Norman: The Design of Everyday Things, revised and expanded edition, Basic Books, 2013; first edition 1988, <https://jnd.org/the-design-of-everyday-things-revised-and-expanded/>
- ISO 9241-11:2018, "Usability: Definitions and concepts", quoted by the National Institute of Standards and Technology, <https://csrc.nist.gov/glossary/term/usability>
- Ivan Edward Sutherland: "Sketchpad: A man-machine graphical communication system", dissertation, Massachusetts Institute of Technology, January 1963, <https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-574.html>
- Engineering and Technology History Wiki, "Milestones: Invention of SRI's Computer Mouse, 1961-1968", <https://ethw.org/Milestones:Invention_of_SRI%27s_Computer_Mouse,_1961-1968>
- Computer History Museum: "Net@50: Did Engelbart's 'Mother of All Demos' Launch the Connected World?", <https://computerhistory.org/blog/net-50-did-engelbart-s-mother-of-all-demos-launch-the-connected-world/>
- IEEE Spectrum: "Of Modes and Men", 1 August 2005, <https://spectrum.ieee.org/of-modes-and-men>
- Larry Tesler: "A Personal History of Modeless Text Editing and Cut/Copy-Paste", interactions, July and August 2012, <https://interactions.acm.org/archive/view/july-august-2012/a-personal-history-of-modeless-text-editing-and-cut-copy-paste>
- Simson Garfinkel: "Undo me!", Salon, 1 June 2000, about Jef Raskin: The Humane Interface, Addison-Wesley, 2000, <https://www.salon.com/2000/06/01/undo/>
- Aza Raskin: "Never Use a Warning When you Mean Undo", A List Apart, 2007, <https://alistapart.com/article/neveruseawarning>
- Jakob Nielsen: "Website Response Times", 20 June 2010, <https://www.nngroup.com/articles/website-response-times/>
- Stuart K. Card, Thomas P. Moran, Allen Newell: "The Keystroke-Level Model for User Performance Time with Interactive Systems", Communications of the ACM, volume 23, number 7, July 1980, <https://iiif.library.cmu.edu/file/Newell_box00072_fld05094_doc0001/Newell_box00072_fld05094_doc0001.pdf>
- David Kieras: "Using the Keystroke-Level Model to Estimate Execution Times", University of Michigan, 1993, <https://www.cs.umd.edu/~golbeck/INST631/KSM.pdf>
- I. Scott MacKenzie: "Fitts' Law", 2018, with the original of 1954 and the forms of the formula, <https://www.yorku.ca/mack/hhci2018.html>
- T. V. Raman: "Emacspeak: A Speech Interface", CHI 1996, <https://www.cs.cornell.edu/info/people/raman/publications/chi96-emacspeak/paper.html>
- Jakob Nielsen: "Why You Only Need to Test with 5 Users", 18 March 2000, <https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/>
- Laura Faulkner: "Beyond the five-user assumption: Benefits of increased sample sizes in usability testing", Behavior Research Methods, Instruments, & Computers 35, 2003, pages 379 to 383, <https://doi.org/10.3758/BF03195514>
