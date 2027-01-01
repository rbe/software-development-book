# A web application from front to back

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can build a small web application and say for every line whether it runs in the browser or on the server.
- **Prerequisites:** chapter @networking, for HTTP and status, and your state from chapter @databases. You need Go, `make`, `curl` and a browser.
- **Why it matters:** Alone: one person can build both halves today, if they know which half a line belongs to. With AI: a page is generated in a minute and looks the same whether the server checks anything or not. The first fix it offers for a CORS error opens the notes to every page.
- **Languages:** Go leads on the server, JavaScript runs in the browser, with HTML and CSS as an overview. Python and Rust do not appear.
- **Aimee:** before: `aimeed` answers everybody on this computer with JSON. After: package `web` with a search page, a page for each note and one for a new note, without login, for this computer only. A guard refuses other `Host` headers, and forms from other origins are turned away. The schema is that of @databases.
- **People:** Håkon Wium Lie and Bert Bos, Brendan Eich.
- **Security Book:** `untrusted-input`: what a visitor sends is only a claim, at the end of the section on forms.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS, the pages in Chromium. No screen reader, no other browser. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
A page for booking the laundry room allows two slots a week, but only a script in the browser checks it. An old tablet does not run the script, and one apartment gets the whole Saturday. The summary returns to the tablet.

## Outline and content
- Two programs, one page: browser and server
  The scene, frontend and backend, the figure.
- Your first page, by hand
  - Step 1: a page is a text
  - Step 2: the server sends it
  - Step 3: the right note, and your own function
  - Copy the rest
  A guided build with a check after each step: a file opened in the browser, then sent by `aimeed` with status 200 for every name, then a template with gaps and the function `note`, written by the reader against `web/note_test.go`. `code/by-hand/` holds the state after step 3. Then commit, branch, copy, `git diff --stat` and the table "What changed".
- HTML: the content
  Elements, attributes, a form as a request, the DOM.
- CSS: the look
  Rules, `rem`, the cascade. Hidden is not secret.
- JavaScript: the behavior
  `search.js` asks the JSON interface and changes the DOM. The page works without it.
- The server: routes, templates, answers
  The routes, `range` in a template, a table that says what runs where.
- Forms, and why you never trust them
  Checks in the browser are comfort, those on the server are the rule. 303 after a `POST`.
- The same-origin policy and CORS: who may read your answers
  - The wrong quick fix
  - What the policy does not stop
  - The address of the house
  `trials/neighbor.go` on another port, the real message of Chromium, the same question with `curl`. Whom the policy protects, why the star is dangerous for Aimee, one origin or one name. Sending is not stopped, so `web.go` has a check for forms. DNS rebinding and the `Host` header.
- Accessibility: usable without a mouse
  The three most common faults, the test with the keyboard, the frame, `role="status"`.
- Exercise: be a difficult visitor
  See below.

## Figures
- `browser-and-server.svg`: which part runs where, and what travels between them. Caption: "All files lie on the server. What matters is where they run. Everything on the red arrow is only a claim."
- `search-page.png`: a real picture of the search page in Chromium. Caption: "The query language works on the page too. The thick frame shows where the keyboard is."

## Exercise
- Part A: past the browser, with F12 and `curl` (15 minutes)
- Part B: the star in the CORS header, tried and taken out, with a test against it (20 minutes)
- Part C: write and find a note without the mouse, with and without the frame (15 minutes)
- Part D: a page for all notes of a month, alone (45 minutes)

## Take care
- In step 2 the `Makefile` of @databases does not know `web/` yet, so the text says `go build`.
- `web/note_test.go` must stay green with `by-hand/web.go` and with the complete package. `test.py` checks both.
- Aimee does answer the page on the other port. It is the browser that withholds the answer.
- A public page meets another question in Chrome since version 142 (Local Network Access). The neighbor on `127.0.0.1` does not.
- The login, its cookies and the attacks XSS and CSRF belong to @login. Here stand only the half sentences that the reader needs.

## New terms
frontend, backend, HTML, template (Vorlage), DOM, CSS, JavaScript, same-origin policy, CORS, accessibility (Barrierefreiheit)

## Sources
- MDN Web Docs, "Introduction to the DOM", <https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction>
- W3C: "A brief history of CSS until 2016", <https://www.w3.org/Style/CSS20/history.html>
- Allen Wirfs-Brock, Brendan Eich: "JavaScript: The First 20 Years", 2020, <https://zenodo.org/record/4960086>
- Go, package html/template, <https://pkg.go.dev/html/template>
- MDN Web Docs, "Same-origin policy", <https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy>
- Chrome for Developers: "New permission prompt for Local Network Access", 9 June 2025, with later updates, <https://developer.chrome.com/blog/local-network-access>
- MDN Web Docs, "Cross-Origin Resource Sharing (CORS)", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS>
- W3C, "Web Content Accessibility Guidelines (WCAG) 2.2", <https://www.w3.org/TR/WCAG22/>
- WebAIM, "The WebAIM Million", report of 2026, <https://webaim.org/projects/million/>
