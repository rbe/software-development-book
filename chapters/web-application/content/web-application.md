# A web application from front to back

**Learning goal:** After this chapter you can build a small web application and say for every line whether it runs in the browser or on the server.

**Prerequisites:** chapter @networking, for HTTP and status, and your state from chapter @databases. You need Go, `make`, `curl` and a browser.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, curl 8.18.0 and SQLite through Go. The pages were tried in Chromium 159, with the keyboard and without JavaScript, and checked with axe-core 4.14.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. A screen reader and other browsers were not tried out. The question that Chrome asks before a page may reach your own computer is described from its documentation. State: 31 December 2026.

## Two programs, one page: browser and server

Noor's apartment building has a web page for the laundry room. Each household may book two slots a week. Whoever clicks on a third one reads in red letters that this is not possible.

One Monday, all of Saturday belongs to apartment 14. Nobody has broken in. The tablet in apartment 14 is old, the script with the red letters does not run on it, and the server wrote down whatever arrived. The rule had only ever existed in the browsers of the honest.

A web application is two programs that look like one. The **frontend** runs in the browser, on a computer that belongs to somebody else. The **backend** runs on your server. The frontend is delivered by the server too, but after that it is out of your hands: the visitor can read it, change it, switch it off or send requests without it.

![On the left the browser with page, look, search.js and form. On the right the server with guard, routes, pages and database. HTML, CSS and JavaScript travel to the browser as text. Addresses and forms come back as claims.](../images/browser-and-server.svg)
*Figure: All files lie on the server. What matters is where they run. Everything on the red arrow is only a claim.*

Today one person builds both halves, and often has the page itself generated in a minute. It looks the same whether the server checks anything or not. So with every line, ask where it runs.

## Your first page, by hand

Aimee is going to get a face. You build its first page yourself, the page that shows one note, in three steps of about ten minutes. Start with your state from chapter @databases, with everything committed.

### Step 1: a page is a text

Make the folder `web/templates` in `aimee`, and in it the file `note.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Terrace boards</title>
</head>
<body>
<main>
  <h1>Terrace boards</h1>
  <p>The boards of the terrace need oil.</p>
</main>
</body>
</html>
```

This is **HTML**, the "HyperText Markup Language". It says what the parts of a page *are*: `h1` is the main heading, `p` a paragraph, and `title` the text on the tab of the browser.

**Check:** Open the file with your browser, by a double click. You see a heading and a sentence, without any server. Change a word in the file and press F5.

### Step 2: the server sends it

Now the page shall come from `aimeed`. Write `web/web.go`. It begins with the imports and the pages:

```go
package web

import (
	"bytes"
	"embed"
	"html/template"
	"log"
	"net/http"

	"example.org/aimee/api"
	"example.org/aimee/store"
)
```

```go {file=by-hand/web.go}
//go:embed templates
var files embed.FS

var pages = template.Must(template.ParseFS(files, "templates/*.html"))

type server struct{ store *store.Store }

// view is what the templates may show.
type view struct{ Note api.Note }
```

`go:embed` packs the folder `templates` into the program when it is built. So a change in a page needs a new build. Next comes the function that says who answers which address. Such a rule is called a *route*:

```go {file=by-hand/web.go}
// New returns the handler for everything that aimeed answers.
func New(notes *store.Store, host string) http.Handler {
	s := &server{notes}
	mux := http.NewServeMux()
	mux.HandleFunc("GET /note/{name}", s.note)
	mux.Handle("/", api.New(notes))
	return mux
}
```

`/` stands for everything without a rule of its own, and the JSON interface goes on answering there. `host` will be needed later. The next function sends a page:

```go {file=by-hand/web.go}
// show fills a template. It writes nothing before the whole page is ready.
func show(w http.ResponseWriter, status int, name string, data any) {
	var page bytes.Buffer
	if err := pages.ExecuteTemplate(&page, name, data); err != nil {
		failed(w, err)
		return
	}
	w.Header().Set("Content-Type", "text/html; charset=utf-8")
	w.WriteHeader(status)
	page.WriteTo(w)
}
```

If something goes wrong, the visitor learns only that, and the log gets the reason:

```go {file=by-hand/web.go}
func failed(w http.ResponseWriter, err error) {
	log.Println("Failed:", err)
	http.Error(w, "Something went wrong in Aimee.", http.StatusInternalServerError)
}
```

And `note`, for now, sends the same page to everybody:

```go
func (s *server) note(w http.ResponseWriter, r *http.Request) {
	show(w, http.StatusOK, "note.html", view{})
}
```

At last, `aimeed` must use the package. In `cmd/aimeed/main.go`, add `"example.org/aimee/web"` to the imports, and in the line with `api.Serve` replace `api.New(notes)`:

```go {file=cmd/aimeed/main.go}
		answered <- api.Serve(ctx, listener, web.New(notes, listener.Addr().String()))
```

Build it with `go build`, because your `Makefile` does not know the folder `web` yet:

```console {os="Linux, macOS"}
$ go build -o bin/ ./cmd/aimeed
$ AIMEE_NOTES=collection bin/aimeed
```

**Windows:** Set `AIMEE_NOTES` as in chapter @operating-system, then start `bin\aimeed.exe`.

**Check:** Predict what comes for a note that does not exist, then ask in a second terminal:

```console {os="Linux, macOS"}
$ curl -i http://127.0.0.1:8080/note/nonsense
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
...
  <h1>Terrace boards</h1>
```

The server claims that all is well, and shows the wrong note. `curl 'http://127.0.0.1:8080/search?q=beer'` still answers in JSON.

### Step 3: the right note, and your own function

First give the page gaps. In `note.html`, replace the title, the heading and the sentence:

```html {file=by-hand/templates/note.html}
  <h1>{{.Note.Title}}</h1>
  <p>{{.Note.Text}}</p>
```

`<title>` gets `{{.Note.Title}}` as well. A page with gaps is a **template**. The double curly brackets are not HTML: the server fills them in before it sends the page.

Now write `note` anew, with the signature that it has. These are the rules:

- The name of the note is `r.PathValue("name")`, and `s.store.Get(name)` returns the note and an error.
- If the error is `fs.ErrNotExist`, the answer is `http.StatusNotFound` with the text `There is no note with this name.`
- Any other error goes to `failed`.
- Otherwise `show` gets the note in a `view`.

You need `errors` and `io/fs` among the imports. Copy the test `web/note_test.go` from the folder `web-application` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into `web`, and work until it is green:

```console {os=all}
$ go test ./web
```

**Check:** Build and start again. <http://127.0.0.1:8080/note/2026-05-23-terrace-boards.txt> shows a real note, and `/note/nonsense` now gives a 404. Then compare your function with ours:

```go {file=web/pages.go}
func (s *server) note(w http.ResponseWriter, r *http.Request) {
	note, err := s.store.Get(r.PathValue("name"))
	if errors.Is(err, fs.ErrNotExist) {
		http.Error(w, "There is no note with this name.", http.StatusNotFound)
		return
	}
	if err != nil {
		failed(w, err)
		return
	}
```

What follows is one line, `show`. Every page of Aimee has this shape: take the question apart, ask the store, choose a status, fill a template.

### Copy the rest

Commit your page. Then make a branch, copy the content of the folder `web-application` of the repository over your `aimee`, all but the folder `query`, and look at what is different:

```console {os="Linux, macOS"}
$ git switch -c web-application
$ git diff --stat
$ make
$ AIMEE_NOTES=collection bin/aimeed
```

The folder `by-hand` holds the page that you have just built, in case you got stuck. You can delete it. Put your target `check` back into the `Makefile`.

**What changed.** Read these files first, in this order:

| File | What it does |
|---|---|
| `web/web.go` | the routes, and a guard in front of them (72 lines) |
| `web/pages.go` | one function for each page: search, note, new note (90 lines) |
| `web/templates/search.html` | the search page (20 lines) |
| `web/static/search.js` | shows the hits without loading the page again (44 lines) |

Open <http://127.0.0.1:8080> and search for `terrace and not winter`:

![The search page of Aimee: links Search and New note, the heading Aimee, a field with the query terrace and not winter and a thick frame around it, the button Search, then "Notes found: 2" with the notes Terrace boards and Café on the roof.](../images/search-page.png)
*Figure: The query language works on the page too. The thick frame shows where the keyboard is.*

## HTML: the content

A browser reads HTML from top to bottom. This is the middle of `web/templates/search.html`:

```html {file=web/templates/search.html}
<main>
  <h1>Aimee</h1>
  <form id="search" action="/" role="search">
    <label for="q">Search your notes</label>
    <input id="q" name="q" type="search" value="{{.Query}}" aria-describedby="hint message">
    <button>Search</button>
    <p id="hint">For example: terrace and not winter, since:2026-05</p>
  </form>
  <p id="message" role="status">{{.Message}}</p>
```

An *element* begins with a tag such as `<main>` and ends with `</main>`. Inside the tag stand *attributes*: `id` gives the element a name that is unique on the page. `form` is something to fill in, and `label` belongs to the field whose `id` stands in `for`.

A form is a request in disguise. Pressing the button sends `GET /?q=terrace+and+not+winter`: `action` is the address, and each field becomes a parameter under its `name`. No JavaScript is needed for that.

The browser turns the text into a tree of objects in its memory, the **Document Object Model** (DOM) [1]. `main` is a node there, with `h1`, `form` and `p` as children. Press F12 to see it. If you change something there, the page changes, and the file on the server does not. Press F5, and your change is gone.

Choose an element for what it is. A `button` can be reached with the keyboard and pressed with the space bar, because the browser knows what a button is. A `div`, a box without a meaning, made to look like a button can do neither.

## CSS: the look

**CSS**, "Cascading Style Sheets", says how things look. A rule names elements and gives them properties:

```css {file=web/static/style.css}
body {
  max-width: 40rem;
  margin: 0 auto;
  padding: 1rem;
  font: 1.1rem/1.5 system-ui, sans-serif;
  color: #0f172a;
  background: #ffffff;
}
```

`rem` is the font size that the reader has set in the browser, so everything grows with it. `max-width` keeps lines short on a wide screen, and on a phone the page is simply narrower. `#message` would mean the element with that `id`, `.text` all elements of the class `text`. If several rules fit, the more precise one wins, and among equals the later one. That is the "cascade".

Håkon Wium Lie proposed such style sheets in October 1994, when the web had no way to give a page a look, and Bert Bos joined with a design of his own. What was new was the question of who decides: the author, the reader or the device. "Cascading" means that the wishes of all of them flow together [2]. That is why a reader who needs large letters can still have them on your page, if you use `rem` and not fixed pixels.

Content and look are separated on purpose. All pages of Aimee share this one file, and a page without it is ugly but complete. Something hidden with CSS is still in the page. If a visitor must not see a note, the server must not send it.

## JavaScript: the behavior

**JavaScript** is the language that every browser runs. It can read and change the DOM, react to the visitor and send requests. `web/static/search.js` does one thing: it shows the hits without loading the page again.

```javascript {file=web/static/search.js}
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const address = "?" + new URLSearchParams({ q: form.q.value });
  try {
    const answer = await fetch("/search" + address);
    show(await answer.json());
    history.replaceState(null, "", "/" + address);
  } catch {
    message.textContent = "Aimee does not answer.";
  }
});
```

The browser calls this function when the form is sent. `preventDefault` stops the normal way. `fetch` asks the JSON interface from chapter @networking, and `await` waits without freezing the page. `replaceState` puts the query into the address bar, so that it can be bookmarked.

For each hit, `entry` builds nodes and `show` hangs them into the DOM:

```javascript {file=web/static/search.js}
function entry(hit) {
  const link = document.createElement("a");
  link.href = "/note/" + encodeURIComponent(hit.source);
  link.textContent = hit.title;
```

If the query has a mistake, `mark` puts the cursor on it, with the position from your parser. Try `ladder and and`. This is something that only the frontend can do.

Some oddities of the language have a simple reason. Brendan Eich wrote its first version for the browser Netscape in ten days in May 1995. The management demanded that it look like Java. Under the surface, Eich put functions as values, as you know them from Lisp, and objects that borrow from other objects [3]. The first version of a program often stays much longer than its author expects, and this one had to stay, because the pages that were written for it are still there.

Now switch JavaScript off in the settings of your browser and search again. It still works: the form sends its request, and the server answers with a complete page. The script is a comfort on top. This order, first a page that works and then the comfort, is the cure for the old tablet in apartment 14, from the visitor's side. The server's side comes now.

## The server: routes, templates, answers

`web/web.go` has grown since you wrote it. These are its routes now:

```go {file=web/web.go}
	mux.Handle("GET /static/", http.FileServerFS(files))
	mux.HandleFunc("GET /{$}", s.search)
	mux.HandleFunc("GET /note/{name}", s.note)
	mux.HandleFunc("GET /new", s.newNote)
	mux.HandleFunc("POST /new", s.add)
```

`{$}` means the address `/` and nothing longer. Below them stand the addresses `/search` and `/notes` of the JSON interface, which `search.js` uses too.

`search` in `web/pages.go` asks parser and database as before. In the end, `show` fills the template. A template can repeat a part:

```html {file=web/templates/search.html}
    {{range .Hits}}
    <li><a href="/note/{{.Source}}">{{.Title}}</a><p>{{.Excerpt}}</p></li>
    {{end}}
```

`range` repeats the line for each hit. The package `html/template` knows that `.Source` stands in an address and `.Title` in running text, and converts each value for its place [4]. A note with a piece of HTML in it therefore appears as you typed it. What this prevents is a topic of chapter @login.

So who runs what?

| File | Lies on | Runs or is read |
|---|---|---|
| `web/*.go`, `store/*.go` | the server | on the server |
| `web/templates/*.html` | the server | the brackets `{{ }}` on the server, the HTML in the browser |
| `web/static/style.css`, `search.js` | the server | in the browser |

`curl` shows the border. Whatever arrives there is frontend, and no `{{` ever does.

## Forms, and why you never trust them

The page "New note" sends a `POST`. Its field for the title has two rules:

```html {file=web/templates/new.html}
    <input id="title" name="title" value="{{.Note.Title}}" maxlength="200" required aria-describedby="message">
```

The browser enforces `maxlength` and `required`. That helps an honest visitor to notice a mistake early. For everybody else it is a suggestion: press F12, delete the word `required`, and send the form empty. So the server checks again, and only its check counts:

```go {file=web/pages.go}
	title := strings.Join(strings.Fields(r.PostForm.Get("title")), " ")
	text := strings.ReplaceAll(r.PostForm.Get("text"), "\r\n", "\n") // forms send \r\n
	if n := utf8.RuneCountInString(title); n == 0 || n > maxTitle || !utf8.ValidString(title+text) {
```

If something is wrong, the same page comes back with a message and with what the visitor has typed. Nobody likes to write a note twice.

If all is well, the answer is a `303 See Other` that leads to the new note. The browser fetches it with `GET`. Without this detour, F5 would send the form again, and you would have the note twice.

> **Remember:** A check in the browser is for the comfort of the visitor. A check on the server is the rule. Send every new form a wrong value with `curl`, and see who complains. That takes a minute, and the finished page does not show it.

The chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book follows what a visitor can send into command lines, files and logs.

## The same-origin policy and CORS: who may read your answers

Many projects run their pages on one port and the interface on another, and sooner or later somebody sits in front of an empty page. Build this situation. `trials/neighbor.go` serves a single page on port 8081, which asks Aimee on port 8080:

```javascript {file=trials/neighbor.go}
  fetch("http://127.0.0.1:8080/search?q=terrace")
    .then((answer) => answer.json())
    .then((found) => show("I can read: " + found.hits.map((hit) => hit.title).join(", ")))
    .catch((error) => show(error.message));
```

Leave `aimeed` running, start the neighbor with `go run trials/neighbor.go`, and predict what <http://127.0.0.1:8081> will show. It says `Failed to fetch`. The reason stands in the console of the browser (F12), here in the words of Chromium:

```text
Access to fetch at 'http://127.0.0.1:8080/search?q=terrace' from origin
'http://127.0.0.1:8081' has been blocked by CORS policy: No
'Access-Control-Allow-Origin' header is present on the requested resource.
```

Who has refused here? Ask Aimee the same with `curl`, and name the neighbor as the origin:

```console {os="Linux, macOS"}
$ curl -i -H 'Origin: http://127.0.0.1:8081' 'http://127.0.0.1:8080/search?q=terrace'
HTTP/1.1 200 OK
...
{"query":"terrace","hits":[{"source":"2026-01-25-winter-terrace.txt", ...
```

Aimee answers everybody. The browser got the same answer, and did not hand it to the script.

The rule behind this is the **same-origin policy**: a script may read only what comes from its own *origin*, that is, from the same protocol, host and port [5]. It protects you, the person at the browser. Every page that you visit runs its scripts on your computer, and there `127.0.0.1` means *your* Aimee. Without the policy, any news page could search your notes for "PIN" while you read. (Since version 142, Chrome also asks you before a page from the internet may reach your own network or computer [6]. Do not build on that, since other browsers may not.)

### The wrong quick fix

**CORS**, "Cross-Origin Resource Sharing", is the way in which a server allows exceptions, with a header in its answer [7]. The error message names the header, and the first piece of advice that you find, or are given by an AI, is this line:

```go
w.Header().Set("Access-Control-Allow-Origin", "*")
```

It works. When we put it into `send` in `api/api.go`, the neighbor showed:

```text
I can read: Terrace in winter, Terrace boards, Café on the roof
```

The star stands for every origin in the world. For a weather service with public data, that is right. Aimee does not ask who is there, so the star publishes your notes to every page that you ever open, and nothing on the screen tells you. A login does not make the shortcut better. For requests with a cookie, browsers refuse the star [7], and the next piece of advice will be to send back whatever origin has asked. That is the star again, written differently.

What helps:

- **One origin.** Let the same server deliver pages and interface. `aimeed` does, and needs no such header.
- **One name.** If a second origin really must read, name exactly that one, and only if all of its pages may see everything.

### What the policy does not stop

It is about reading. A page from elsewhere may still *send* you something, for example a form [5]. The browser shows its sender no answer, but the note would be stored. For requests that no form can send, such as JSON with `POST`, the browser first asks with the method `OPTIONS`, in a *preflight*. Aimee gives a `405`, and the real request never leaves. For the forms, there is a line in `web.go`:

```go {file=web/web.go}
	return s.guard(http.NewCrossOriginProtection().Handler(mux))
```

It turns away forms from other origins. In chapter @login you will switch it off and see what happens.

### The address of the house

The policy goes by names, and that leaves a gap. A stranger owns `evil.example` and lets this name lead to `127.0.0.1` a moment after you have opened the page. For your browser, Aimee is now a part of `evil.example`, and the page may read its answers. This is called *DNS rebinding*. But the browser still sends the name it knows, so `guard` compares:

```go {file=web/web.go}
		if r.Host != s.host {
			http.Error(w, "Aimee has another address: "+s.host, http.StatusMisdirectedRequest)
			return
		}
```

```console {os="Linux, macOS"}
$ curl -i -H 'Host: evil.example' http://127.0.0.1:8080/
HTTP/1.1 421 Misdirected Request
```

This is also why <http://localhost:8080> is refused: for the browser and for Aimee, it is another name.

## Accessibility: usable without a mouse

**Accessibility** means that people can use a page whatever they see with, hear with or type with. Some cannot hold a mouse. Some have the page read aloud by a *screen reader*. Others stand in the sun with a phone, or have a broken touchpad this week. The guidelines for it are called WCAG [8].

In February 2026, WebAIM examined the home pages of a million websites automatically and found faults in 95.9 percent of them [9]. The three most common ones are easy to avoid:

| Fault | Pages [9] | In Aimee |
|---|---|---|
| text with too little contrast | 83.9 % | at least 4.5 to 1, as WCAG asks [8] |
| images without a description | 53.1 % | there are none |
| fields without a label | 51 % | `<label for="q">` |

Do the test that costs nothing: put the mouse away. Search, open a hit and write a new note, only with Tab, Shift and Tab, Enter and the space bar. All of it must be reachable, in a sensible order, and you must always see where you are [8]. This rule draws the frame:

```css {file=web/static/style.css}
:focus-visible {
  outline: 3px solid #8a5a00;
  outline-offset: 2px;
}
```

Many style sheets contain `outline: none`, because somebody found the frame ugly. After that, whoever uses the keyboard no longer knows where they are.

The keyboard works in Aimee because it uses real links, buttons and fields. Only one place needed extra help. When `search.js` changes the hits, somebody who sees the page notices, and somebody who listens does not. `role="status"` on the message tells the screen reader to read out "Notes found: 2" at the next pause.

A program such as axe finds a missing label. It found no fault in the pages of Aimee. Whether the order makes sense and the message helps, it cannot say. For that, ask somebody who uses a screen reader every day.

## Exercise: be a difficult visitor

Use a database of its own: start with `AIMEE_DB=practice.db AIMEE_NOTES=collection bin/aimeed`.

### Part A: past the browser (15 minutes)

1. On the page "New note", press F12, take the word `required` out of the field, and send the form empty. Who complains now, and what is the status?
2. Send a title of more than 200 characters with `curl`. The browser would not have let you.
3. Save a note with the title `Hello <i>you</i>`. Write down first what you will see on its page, and what in its source code (Ctrl and U).

### Part B: open the door, and close it again (20 minutes)

Put the line with the star into `send` in `api/api.go`, build, and open the neighbor's page once more. Then replace the star by `http://127.0.0.1:9999`. Predict the message in the console. Take the line out again, and write a test that fails when somebody puts it back.

### Part C: put the mouse away (15 minutes)

Write a note and find it again, only with the keyboard. Then remove the rule `:focus-visible` from `style.css`, put `outline: none` in its place for all elements (`*`), build, and try once more. Put the rule back.

### Part D: on your own (45 minutes)

Build a page `/month/2026-05` with all notes of one month: a route, a function, a template, a test. The package `query` has `Since` and `Before`, and the store answers a tree. What do you answer for `/month/pancake`? There is no solution for this part.

<details>
<summary>Hints for the solution</summary>

**Part A.** The server complains, with a `400` and the message "A note needs a title of up to 200 characters." For the long title, this line needs a shell with `seq`:

```console {os="Linux, macOS"}
$ curl -i --data-urlencode "title=$(seq -s x 300)" http://127.0.0.1:8080/new
```

It gives a `400` too. The title of the third note appears as you typed it, and in the source code as `Hello &lt;i&gt;you&lt;/i&gt;`.

**Part B.** With the star, the neighbor reads the titles. With another origin, the browser compares and refuses again, and the message names the origin that would have been allowed. For the test, ask `/search?q=x` in `web/web_test.go`, and look at `answer.Header.Get("Access-Control-Allow-Origin")`. It must be empty.

**Part C.** Everything still works, but you no longer see where you are. To know it, you would have to count the presses of Tab.

</details>

### How to check your solution

- Part A: counter-check: a title of exactly 200 characters is stored.
- Part B: your test is red with the line and green without it. `git diff` shows only the test.
- Part C: `git diff` shows no change in `style.css`.
- Part D: your test asks for a month with notes, one without, and one that is none.

## Summary

- Frontend is what runs in the browser, and there the visitor is in charge. HTML says what something is, CSS how it looks, JavaScript what it does.
- A route leads an address to a function. The function takes the question apart, asks the store, chooses a status and fills a template.
- The server checks every value again. A rule that exists only in the browser is a request.
- The same-origin policy keeps foreign pages from reading your answers. A CORS header opens it, and a star opens it for everybody.
- Serve page and interface from one origin, and answer only to your own name.
- Use the page once without a mouse.

The laundry room now counts on the server. Apartment 14 has two slots a week and still the old tablet. On it, the page says so in black letters, because the red came with the script.

### Review questions

1. A shop calculates the total price in JavaScript and sends it along with the order. What is wrong, and who should calculate?
2. You change a template, press F5, and the page is the same as before. Why?
3. A page shows "Failed to fetch", and `curl` gets the right answer from the same address. Where do you look?
4. Aimee listens only on `127.0.0.1`. Why would `Access-Control-Allow-Origin: *` still be a danger?
5. An assistant builds a "Delete" button as `<div onclick="location='/delete?id=5'">`. Find two faults.

<details>
<summary>Answers</summary>

1. The visitor can send any total. The browser may show one for comfort, but the server calculates it from its own prices.
2. `go:embed` has packed the old template into the program. Build it again and restart it.
3. In the console of the browser. The server has answered, and the browser withholds the answer because page and interface have different origins.
4. Your browser runs on the same computer. With the star, every page that you open may ask Aimee and read the answer.
5. A `div` cannot be reached with the keyboard, and a screen reader does not call it a button. And the click sends a `GET`, which should never change anything: a browser or a search engine that fetches the link would delete.

</details>

### New terms

frontend, backend, HTML, template, DOM, CSS, JavaScript, same-origin policy, CORS, accessibility. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee now has pages, and you have written the first one. But it still answers everybody who can reach it. On one computer with one person, that is fine. As soon as a second person uses it, it has to know who is there, and that is where the attacks begin. Both are in chapter @login.

## Sources {-}

1. MDN Web Docs, "Introduction to the DOM", <https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction>
2. W3C: "A brief history of CSS until 2016", <https://www.w3.org/Style/CSS20/history.html>
3. Allen Wirfs-Brock, Brendan Eich: "JavaScript: The First 20 Years", 2020, <https://zenodo.org/record/4960086>
4. Go, package html/template, <https://pkg.go.dev/html/template>
5. MDN Web Docs, "Same-origin policy", <https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy>
6. Chrome for Developers: "New permission prompt for Local Network Access", 9 June 2025, with later updates, <https://developer.chrome.com/blog/local-network-access>
7. MDN Web Docs, "Cross-Origin Resource Sharing (CORS)", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS>
8. W3C, "Web Content Accessibility Guidelines (WCAG) 2.2", <https://www.w3.org/TR/WCAG22/>
9. WebAIM, "The WebAIM Million", report of 2026, <https://webaim.org/projects/million/>

Noor, the laundry room and apartment 14 are invented.
