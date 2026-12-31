# A web application from front to back

**Learning goal:** After this chapter you can build a small web application and say for every line whether it runs in the browser or on the server.

**Prerequisites:** chapter @networking, for HTTP, status and TLS, and your state from chapter @databases. You need Go, `make`, `curl` and a browser.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, go-oidc 3.22.0, curl 8.18.0 and SQLite through Go. The pages were tried in Chromium 159, with mouse, with the keyboard alone and without JavaScript, also over HTTPS behind the program `front.go` of chapter @networking, and checked with axe-core 4.14.1. A screen reader, other browsers, a real identity provider, macOS and Windows were not tried out. State: December 2026.

## Two programs, one page: browser and server

Noor's apartment building has a web page for the laundry room. Each household may book two slots a week. Whoever clicks on a third one reads in red letters that this is not possible.

One Monday, all of Saturday belongs to apartment 14. Nobody has broken in. The tablet in apartment 14 is old, the script with the red letters does not run on it, and the server wrote down whatever arrived. The rule had only ever existed in the browsers of the honest.

A web application is two programs that look like one. The **frontend** runs in the browser, on a computer that belongs to somebody else. The **backend** runs on your server. The frontend is delivered by the server too, but after that it is out of your hands: the visitor can read it, change it, switch it off or send requests without it.

![On the left the browser with page, look, search.js and cookie. On the right the server with guard, login, pages and database. HTML, CSS and JavaScript travel to the browser as text. Addresses, forms and cookies come back as claims.](../images/browser-and-server.svg)
*Figure: All files lie on the server. What matters is where they run. Everything on the red arrow is only a claim.*

One person can build both halves today, and the figure is what keeps them apart in your head. An AI delivers a handsome page in a minute, and the page looks the same whether the server checks anything or not.

### Aimee gets a face

Copy from the folder `web-application` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) into your `aimee`: the folders `web`, `store`, `cmd`, `clients` and `trials`, and the files `go.mod`, `go.sum`, `Makefile`, `README.md` and `.gitignore`. New is the package `web`. Build, make a user, and start:

```console {os="Linux, macOS"}
$ make
$ bin/aimeed user noor
Password for noor, at least 15 characters:
noor can log in now.
$ AIMEE_NOTES=collection bin/aimeed
Watching collection: 40 notes
Stored in aimee.db: 40 notes, after 21 ms
Listening on http://127.0.0.1:8080
```

What you type as a password stays invisible. In this chapter it is `correct horse battery staple`. Open <http://127.0.0.1:8080>, log in and search for `terrace and not winter`:

![The search page of Aimee: links Search and New note, a button Log out noor, the heading Aimee, a field with the query terrace and not winter and a thick frame around it, the button Search, then "Notes found: 2" with the notes Terrace boards and Café on the roof.](../images/search-page.png)
*Figure: The query language works on the page too. The thick frame shows where the keyboard is.*

**Windows:** Build with `go build -o bin/ ./cmd/aimeed`.

## HTML: the content

**HTML**, the "HyperText Markup Language", says what the parts of a page *are*. A browser reads it from top to bottom. This is the middle of `web/templates/search.html`:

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

An *element* begins with a tag such as `<main>` and ends with `</main>`. Inside the tag stand *attributes*: `id` gives the element a name that is unique on the page. `h1` is the main heading, `p` a paragraph, `form` something to fill in, and `label` belongs to the field whose `id` stands in `for`. The double curly brackets are not HTML. The server fills them in, as you will see.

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
    if (answer.status === 401) {
      location.href = "/login";
      return;
    }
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

`web/web.go` says which function answers which address, in what is called a *route*:

```go {file=web/web.go}
	mux.Handle("GET /{$}", s.members(s.search, toLogin))
	mux.Handle("GET /note/{name}", s.members(s.note, toLogin))
	mux.Handle("GET /new", s.members(s.newNote, toLogin))
	mux.Handle("POST /new", s.members(s.add, toLogin))
```

`{$}` means the address `/` and nothing longer. `members` lets only users in who are logged in and sends the others to `toLogin`. The routes `/search` and `/notes` of the JSON interface have the same guard in front, with an error instead of a page. If you forget the guard there, the page asks for a password, and `curl` gets everything without one.

`search` in `web/pages.go` asks parser and database as before. In the end, `show` fills a *template*, a page with gaps:

```html {file=web/templates/search.html}
    {{range .Hits}}
    <li><a href="/note/{{.Source}}">{{.Title}}</a><p>{{.Excerpt}}</p></li>
    {{end}}
```

`range` repeats the line for each hit. The package `html/template` knows that `.Source` stands in an address and `.Title` in running text, and converts each value for its place [4]. What this prevents, you will see in [the section on foreign code](#xss-and-csrf-foreign-code-in-your-page).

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

> **Remember:** A check in the browser is for the comfort of the visitor. A check on the server is the rule. When an AI has built a form for you, send it a wrong value with `curl` and see who complains.

## Login, sessions and cookies

Two questions are often mixed up. **Authentication** asks who you are. **Authorization** asks what you may do. A login answers the first. In Aimee, the second still has a short answer: whoever is logged in may see everything. Notes that belong to one person come in chapter @secure-programs.

### The password

The database must be able to check a password without knowing it, because databases get stolen. The cryptographic hash function from chapter @data-structures helps: from the hash there is no way back. But a thief can guess, and the usual hash functions are built for speed. On our machine, one SHA-256 took 0.0001 ms. *Argon2id* is slow on purpose and also fills memory, which makes many guesses at once expensive. With the smallest values that OWASP recommends [5], one guess took 27 ms, a quarter of a million times as long:

```go {file=web/password.go}
func Hash(password string) string {
	salt := make([]byte, 16)
	rand.Read(salt) // never fails
	key := argon2.IDKey([]byte(password), salt, rounds, memory, lanes, 32)
```

The *salt* is a random value that is stored next to the hash. It makes two equal passwords look different, so a thief has to attack each one separately. The minimum of 15 characters follows NIST, the American institute for standards, which asks for that length where the password is the only proof, and forbids rules such as "at least one digit" [6]. NIST also wants a comparison with a list of known passwords. Aimee does not have that yet.

### The session

HTTP forgets you after each answer. Nobody wants to send the password with every click, so the server hands out a ticket. A **session** is the time between login and logout, and the ticket is a random text in a **cookie**: a small value that the server sends once and the browser sends back with every request. Look at both:

```console {os="Linux, macOS"}
$ curl -s -i 'http://127.0.0.1:8080/search?q=beer'
HTTP/1.1 401 Unauthorized
...
{"error":"log in first"}
$ curl -s -i -c cookies.txt -d name=noor --data-urlencode 'password=correct horse battery staple' http://127.0.0.1:8080/login
HTTP/1.1 303 See Other
Location: /
Set-Cookie: session=YJBQ5NJCVJXPAMA64GPQME7K2A; Path=/; Max-Age=604800; HttpOnly; SameSite=Lax
...
$ curl -s -b cookies.txt 'http://127.0.0.1:8080/search?q=beer'
{"query":"beer","hits":[{"source":"2026-05-14-beer-garden.txt", ...
```

`-c` stores the cookies, `-b` sends them. Whoever has this line *is* Noor for the next seven days, without a password. That is why it needs protection:

```go {file=web/web.go}
	return &http.Cookie{
		Name:     s.cookieName(name),
		Value:    value,
		Path:     "/",
		MaxAge:   int(lasts.Seconds()),
		HttpOnly: true,
		Secure:   s.https,
		SameSite: http.SameSiteLaxMode,
	}
```

| Setting | Effect [7] |
|---|---|
| `HttpOnly` | JavaScript cannot read the cookie |
| `Secure` | the browser sends it only over HTTPS |
| `SameSite=Lax` | a form on a foreign site is sent without it, a link from there with it |

On your own computer, Aimee speaks plain HTTP, so `Secure` is off. With the setting `AIMEE_ADDRESS=https://...`, it is on, and the name becomes `__Host-session`. Browsers accept such a name only over HTTPS and only from this very host.

The database stores a hash of the ticket. Here the fast SHA-256 is enough, since nobody guesses 128 random bits. `POST /logout` deletes the row, and from then on even a copied cookie is worthless.

A program such as `ask.py` needs a ticket too. It takes it from the variable `AIMEE_SESSION`.

Lou Montulli invented the cookie at Netscape in 1994, so that a website could remember a visitor between two clicks. That advertising companies would follow people with it from site to site was not the plan. "It was not intended to be so", Montulli says today [8]. Think of that when you build something that recognizes people: somebody else will find a second use for it.

## Login through another service: OAuth 2.0 and OpenID Connect

You know the button "Log in with ...". Another service, the *identity provider*, checks the password and tells the application who has come. How can it do that without giving the password away?

It began with another problem. A print shop wants to fetch your photos from another website. You could give it your password. Then it could also read your mail, for as long as it likes, and would keep the password somewhere. **OAuth 2.0**, a standard from 2012, gives the shop *limited* access in place of the password [9]: an *access token*, a ticket for certain things and a certain time.

That is authorization. An access token says "the bearer may fetch photos" and not who the bearer is. **OpenID Connect** puts the login on top of it, a "simple identity layer" in the words of the standard [10]. It adds an *ID token*, a signed statement: "I, this provider, say that this person has logged in, for this application."

### The way there and back

For practice you need no account anywhere. `trials/practice.go` is a small provider on your own computer. It replaces the password by two buttons and prints all requests that it gets. Start it in a second terminal, then stop `aimeed` and start it with three more settings:

```console {os="Linux, macOS"}
$ go run trials/practice.go
```

```console {os="Linux, macOS"}
$ export AIMEE_OIDC_ISSUER=http://localhost:9000
$ export AIMEE_OIDC_ID=aimee AIMEE_OIDC_SECRET=practice-secret
$ AIMEE_NOTES=collection bin/aimeed
```

With a real provider, you register your application first and get id and secret there. A real secret belongs into the environment and never into the source code.

![Three columns, Aimee, browser and provider. Aimee sends the browser to the provider with state, nonce and code_challenge. The provider asks for the password and sends the browser back with a code. Aimee exchanges the code directly with the provider for a signed ID token, checks it and begins a session.](../images/login-flow.svg)
*Figure: The browser carries only a code. The proof goes straight from server to server.*

Log in with your password and press "Connect my account at localhost:9000", then "I am Noor". Now read what the provider has printed. When it started, Aimee had asked for its description:

```text
GET /.well-known/openid-configuration
```

The answer lists the provider's addresses and leads to its public keys. Then the browser arrived (steps 1 and 2). This is one line, broken up here:

```text
GET /authorize?client_id=aimee
    &code_challenge=jlevarPnyjPmr6pQEwhukDxWenuoVDIG7aSG_4YMyVA
    &code_challenge_method=S256
    &nonce=OCONBDGSQ7TSW3NABIGKF4ZYSB
    &redirect_uri=http%3A%2F%2F127.0.0.1%3A8080%2Flogin%2Fback
    &response_type=code
    &scope=openid
    &state=4MTZPYR5UJEP5SAGWUAUALBSPE
```

`scope` says what Aimee wants to know: with `openid`, only who it is. `redirect_uri` is the way back. The provider compares it character by character with the registered one [11]. Otherwise a stranger could have your code sent to an address of the stranger's own.

After the button, the browser comes back to that address with two parameters, `code` and `state` (steps 3 and 4). The code is no proof. It passed through the browser, where anybody can type anything. Aimee exchanges it, without the browser (step 5):

```text
POST /token
    code = VGX2YXR72XQEPUV3STXSHCI5JE
    code_verifier = f1gMeyrSwRDcYz8EVVk5ITrmJwHvZHnt79rHxdRPNuc
    grant_type = authorization_code
    redirect_uri = http://127.0.0.1:8080/login/back
```

The client secret travels along in a header. In return comes the ID token (step 6), as text with a signature of the kind you know from certificates. Its content:

```json
{
  "aud": "aimee",
  "exp": 1798508575,
  "iat": 1798508275,
  "iss": "http://localhost:9000",
  "nonce": "OCONBDGSQ7TSW3NABIGKF4ZYSB",
  "sub": "248289"
}
```

`sub`, the *subject*, is the person's number at this provider. It is never given to anybody else [10]. So Aimee remembers `iss` and `sub` together, and no mail address, because an address can pass to another person.

### Three secrets for the way

Before it sends the browser off, Aimee makes three random values and keeps them in a cookie that lasts ten minutes:

```go {file=web/other.go}
	state, nonce, verifier := rand.Text(), rand.Text(), oauth2.GenerateVerifier()
	http.SetCookie(w, s.cookie("trip", state+"."+nonce+"."+verifier, 10*time.Minute))
	address := s.other.config.AuthCodeURL(state, oidc.Nonce(nonce), oauth2.S256ChallengeOption(verifier))
```

| Value | Comes back in | Stops |
|---|---|---|
| `state` | the address | a login that began in another browser. Otherwise a stranger could send you a link that logs you in to the *stranger's* account |
| `nonce` | the ID token | a token that was issued for another login |
| `code_verifier` | Aimee sends it in step 5 | a stolen code. The provider got its hash in step 2 and compares. This is called PKCE |

They overlap, and today's recommendation is to use PKCE even where the application has a secret [11].

### Check the proof

Aimee does not do the cryptography itself. The libraries `golang.org/x/oauth2` and `go-oidc` do. Still, you must know what has to be checked, because each forgotten check is an open door:

```go {file=web/other.go}
	proof, err := o.verifier.Verify(ctx, raw) // signature, issuer, audience, expiry
	if err != nil {
		return nil, err
	}
	if proof.Nonce != nonce {
		return nil, errors.New("the ID token belongs to another login")
	}
```

The one most easily forgotten is `aud`, the audience. A token for the print shop is genuine and says who you are. If Aimee accepted it, the owner of the print shop could log in as you. `TestSpoiledProofs` sends four tokens with a valid signature: for another application, from another issuer, expired, and with a foreign nonce. All four must be refused.

### Known is not allowed

Log out, press "Log in through localhost:9000", and choose "I am somebody else". The provider vouches for this person correctly, and Aimee answers:

```text
Aimee does not know this account. Log in with your password and connect it first.
```

With a big provider, half the world can prove who they are. Whether they may enter is authorization, and it stays your decision. Only somebody who is logged in already can connect an account. After that, Aimee begins a session of its own with its own cookie, and the ID token has done its work.

What do you hand over? The provider learns that you use Aimee, when and how often. It vouches only for the fact that somebody could open the account there. Whoever takes over that account gets into Aimee, and if the provider locks you out, this door is closed. So Aimee keeps the password as a second one. In return, you may get things that you would not build yourself, such as a second proof on the phone, or *passkeys*, which replace the password by a key in your device. The chapter ["One Password for Everything"](https://github.com/rbe/security-book/blob/main/chapters/one-password/content/one-password.md) of the Security Book explains them.

## Limit the attempts to log in

The hash slows down a thief who has the database. Somebody without it can still try passwords at the door. **Rate limiting** means accepting only so many requests in a certain time.

The simple solution counts wrong passwords for each account and locks it after five. Then anybody who knows your name can lock you out by typing nonsense five times, every morning before breakfast.

Counting by network address has two faults. Attackers have many addresses, and a whole office often shares one. For Aimee, every request comes from `127.0.0.1` anyway, because a program in front does the TLS. That program can limit by address. The chapter ["The Web Proxy as a Doorkeeper"](https://github.com/rbe/security-book/blob/main/chapters/web-proxy/content/web-proxy.md) of the Security Book sets one up, and even puts the login in front of an application that has none.

OWASP describes a third way, "device cookies" [12]. After a successful login, the browser gets a second cookie that lasts a year. It opens nothing. It only says "Noor has logged in here before":

```go {file=web/login.go}
func (s *server) counterFor(r *http.Request, name string) string {
	device := s.token(r, store.Device)
	if user, err := s.store.UserByToken(store.Device, device); err == nil && user.Name == name {
		return device
	}
	return "strangers"
}
```

A known browser has its own counter. All others share one, so trying many names does not help either. Five wrong attempts are free. Then the wait doubles, from four seconds up to a minute:

```go {file=web/limit.go}
	c.wrong++
	c.last = now
	if c.wrong >= free {
		c.until = now.Add(min(firstWait<<min(c.wrong-free, 10), longest))
	}
```

During the wait, even the right password is refused, with status `429 Too Many Requests`. One attempt per minute makes 1,440 a day, and a stranger who tries the most popular passwords is busy for a while. Noor, meanwhile, logs in from the usual browser and notices nothing.

One detail matters: an attempt counts as wrong *before* the password is checked, and is taken back if it was right. If you count afterwards, a thousand requests at the same moment all pass the check. It is the gap from chapter @concurrency again.

The price is small and real. During an attack, Noor has to wait on a new device. And one shared counter fits a few users. With many, you would count for each account.

## XSS and CSRF: foreign code in your page

Two attacks abuse the trust between a browser and a page. Try them only against your own Aimee.

### XSS: a note that is a program

**Cross-site scripting** (XSS) means that a stranger's text arrives in your page as HTML and runs there as a program. `trials/stranger.go` has a page that is **faulty on purpose**. It pastes the query into its HTML:

```go {file=trials/stranger.go}
		fmt.Fprintf(w, "<h1>You searched for %s</h1>", r.FormValue("q"))
```

Start it with `go run trials/stranger.go`, predict what happens, and open this address:

```text
http://localhost:8082/echo?q=<script>alert("I am in")</script>
```

The browser cannot know that the script came from the address and not from the programmer. It runs with all rights of the page. In Aimee, it could read all notes and send new ones. It is SQL injection with another victim, and the cure is the same: a value must stay a value.

In Go, `html/template` does it. Save the same text as a note in Aimee, and the server sends:

```html
<p class="text">&lt;script&gt;alert(&#34;I am in&#34;)&lt;/script&gt;</p>
```

`&lt;` stands for the character `<`, which begins a tag no longer. In JavaScript, `textContent` does the same. Its neighbor `innerHTML` reads the text as HTML, and it is the word to look for in generated frontend code.

Should one place slip through, there is a second net. `guard` puts a header on every answer, the *Content Security Policy*:

```go {file=web/web.go}
	policy := "default-src 'none'; style-src 'self'; script-src 'self'; connect-src 'self'; " +
		"base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
```

`script-src 'self'` allows only scripts from files of Aimee itself. When we smuggled `<img src=x onerror="alert(1)">` into the page through `innerHTML`, Chromium refused to run it. `HttpOnly` helps too: the script cannot carry the session cookie away.

### CSRF: a foreign page with your cookie

**Cross-site request forgery** (CSRF) needs no fault in your HTML. A foreign page contains a form that leads to *your* application, and your browser politely adds your cookie. Open <http://127.0.0.1:8082/prize> while you are logged in to Aimee, and collect your prize. The form behind the button wants to store a note, "Pay the stranger". You see:

```text
cross-origin request detected from Sec-Fetch-Site header
```

Browsers say in the header `Sec-Fetch-Site` where a request comes from, and no page can change that. Go's library compares it, for every method except `GET`, `HEAD` and `OPTIONS` [13]. One line in `web.go` puts this check in front of all routes:

```go {file=web/web.go}
	return s.guard(http.NewCrossOriginProtection().Handler(mux)), nil
```

It follows that a `GET` must never change anything. That is why Aimee's logout is a form and no link.

Does `SameSite=Lax` not do this already? Only partly. For cookies, a *site* is the name without the port, so the prize page on port 8082 of `127.0.0.1` counts as the same site as Aimee. The exercise lets you see it.

### The address of the house

Chapter @networking left one gap open. A stranger owns `evil.example` and lets this name lead to `127.0.0.1` a moment after you have opened the page. For your browser, Aimee is now a part of `evil.example`, and the page may read its answers. This is called *DNS rebinding*. But the browser still sends the name it knows, so `guard` compares:

```go {file=web/web.go}
		if r.Host != s.host {
			http.Error(w, "Aimee has another address: "+s.host, http.StatusMisdirectedRequest)
			return
		}
```

```console {os="Linux, macOS"}
$ curl -i -H 'Host: evil.example' http://127.0.0.1:8080/login
HTTP/1.1 421 Misdirected Request
```

This is also why <http://localhost:8080> is refused. The chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book tries XSS and CSRF with every protection switched on and off.

## Accessibility: usable without a mouse

**Accessibility** means that people can use a page whatever they see with, hear with or type with. Some cannot hold a mouse. Some have the page read aloud by a *screen reader*. Others stand in the sun with a phone, or have a broken touchpad this week. The guidelines for it are called WCAG [14].

In February 2026, WebAIM examined the home pages of a million websites automatically and found faults in 95.9 percent of them [15]. The three most common ones are easy to avoid:

| Fault | Pages [15] | In Aimee |
|---|---|---|
| text with too little contrast | 83.9 % | at least 4.5 to 1, as WCAG asks [14] |
| images without a description | 53.1 % | there are none |
| fields without a label | 51 % | `<label for="q">` |

Do the test that costs nothing: put the mouse away. Log in, search, open a hit and log out, only with Tab, Shift and Tab, Enter and the space bar. All of it must be reachable, in a sensible order, and you must always see where you are [14]. This rule draws the frame:

```css {file=web/static/style.css}
:focus-visible {
  outline: 3px solid #8a5a00;
  outline-offset: 2px;
}
```

Many style sheets contain `outline: none`, because somebody found the frame ugly. After that, whoever uses the keyboard no longer knows where they are.

The keyboard works in Aimee because it uses real links, buttons and fields. Only one place needed extra help. When `search.js` changes the hits, somebody who sees the page notices, and somebody who listens does not. `role="status"` on the message tells the screen reader to read out "Notes found: 2" at the next pause.

A program such as axe finds a missing label. It found no fault in the five pages of Aimee. Whether the order makes sense and the message helps, it cannot say. For that, ask somebody who uses a screen reader every day.

## Exercise: be your own stranger

Use a database of its own for this. Make a user with `AIMEE_DB=practice.db bin/aimeed user noor`, and start with `AIMEE_DB=practice.db AIMEE_NOTES=collection bin/aimeed`.

### Part A: a note with a script (15 minutes)

Save a note with the title `Hello <i>you</i>` and the text `<script>alert(1)</script>`. Write down first what you will see on the page of the note and in its source code (Ctrl and U). Then change `"html/template"` to `"text/template"` in the imports of `web/web.go`, build, and look again. What still holds the script back?

### Part B: past the browser (15 minutes)

1. Ask for the search page, for `/search?q=beer` and for a single note with `curl`, without a cookie. Which status do you expect each time?
2. Log in with `curl` as shown above, and send a title of more than 200 characters to `/new`. The browser would not have let you.
3. Send `POST /logout` with the same cookie, and then ask for `/search?q=beer` with it once more. The file `cookies.txt` has not changed. Who has forgotten you?

### Part C: guess (15 minutes)

Log in and out in your normal browser. Then open a private window and try wrong passwords for `noor` until Aimee makes you wait. Try the right one during the wait. At the same time, log in from the normal window. What happens to the wait if you restart `aimeed`?

### Part D: remove a lock (20 minutes)

In `web/web.go`, replace `http.NewCrossOriginProtection().Handler(mux)` by `mux`. Build and log in. Open the prize page once as `http://localhost:8082/prize` and once as `http://127.0.0.1:8082/prize`, and press the button. Predict both results. Which lock works in which case? Put the line back.

### Part E: on your own (45 minutes)

Build a button "Log out everywhere" that ends all sessions of a user. Name for each line that you write where it runs. Then write a test that logs in with two browsers. There is no solution for this part.

<details>
<summary>Hints for the solution</summary>

**Part A.** You see the characters as you typed them, and `&lt;` in the source code. With `text/template`, `you` is in italics, so foreign HTML is in the page. The script still does not run, because of `script-src 'self'`. That is the second net, and you should not live in it.

**Part B.** `303` to the login, `401`, and `303` or `401`, depending on whether you asked for `/note/...` or `/notes/...`. For the long title, this line needs a shell with `seq`:

```console {os="Linux, macOS"}
$ curl -s -i -b cookies.txt --data-urlencode "title=$(seq -s x 300)" http://127.0.0.1:8080/new
```

It gives a `400`. `curl -b cookies.txt -X POST http://127.0.0.1:8080/logout` deletes the row in the database. The cookie is the same as before, and the server no longer knows it.

**Part C.** The sixth attempt gets the message, and the right password does too. The normal window has a device cookie and its own counter. A restart forgets the counters, since they are only in memory. An attacker who can restart your service has better ideas than guessing, but a crash would help them too.

**Part D.** From `localhost`, you land on the login page: for the browser, that is another site, and `SameSite=Lax` keeps the cookie back. From `127.0.0.1`, the note "Pay the stranger" is stored. The site is the same, only the port differs, so the cookie is sent.

</details>

### How to check your solution

- Part A: `go test ./web` is red with `text/template` and green after you put the line back.
- Part B: counter-check: with the cookie, the same requests give `200`.
- Part C: `go test -run 'Limiter|Owner' ./web` tests the same with a clock that the test turns.
- Part D: with the line back in place, both ways end with `cross-origin request detected`.

## Summary

- Frontend is what runs in the browser, and there the visitor is in charge. HTML says what something is, CSS how it looks, JavaScript what it does.
- The server checks every value again. A rule that exists only in the browser is a request.
- Authentication asks who you are, authorization what you may do.
- A session lasts from login to logout. A random ticket in a cookie stands for it: protect it like a password, and make it end.
- OAuth 2.0 gives limited access without a password. OpenID Connect adds a signed statement about who has logged in. Check signature, issuer, audience, expiry and nonce, and decide yourself who may enter.
- Slow down guessing in such a way that a stranger cannot lock out the owner.
- Foreign text stays text, a `GET` changes nothing, and requests from other sites are refused.
- Use the page once without a mouse.

The laundry room now counts on the server. Apartment 14 has two slots a week and still the old tablet. On it, the page says so in black letters, because the red came with the script.

### Review questions

1. A shop calculates the total price in JavaScript and sends it along with the order. What is wrong, and who should calculate?
2. Why does the database store Argon2id hashes for passwords, but plain SHA-256 for session tickets?
3. An application accepts every ID token with a valid signature of the provider. What does an attacker need to log in as you?
4. Why does locking an account after five wrong passwords help an attacker?
5. An assistant builds a "Delete" button as `<div onclick="location='/delete?id=5'">`. Find three faults.

<details>
<summary>Answers</summary>

1. The visitor can send any total. The browser may show one for comfort, but the server calculates it from its own prices.
2. People choose passwords that can be guessed, so each guess must be expensive. A ticket of 128 random bits cannot be guessed, and it is checked with every request, so it should be cheap.
3. A token that the same provider issued about you for another application, for example one that the attacker runs. The check of `aud` stops this.
4. It gives strangers a switch with which they can lock out the owner. The attacker does not get in, but neither do you.
5. A `div` cannot be reached with the keyboard, and a screen reader does not call it a button. A `GET` changes something, so a link or a fetch in advance deletes. And the check against foreign sites does not look at `GET`.

</details>

### New terms

frontend, backend, HTML, CSS, JavaScript, DOM, session, cookie, authentication, authorization, OAuth 2.0, OpenID Connect, rate limiting, cross-site scripting, cross-site request forgery, accessibility. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee now has pages, a login and three locks. The browser can use them, and so can you, because you built them. Whether anybody else can is another question, and no test in Go answers it. Chapter @usability shows how to find out.

## Sources {-}

1. MDN Web Docs, "Introduction to the DOM", <https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction>
2. W3C: "A brief history of CSS until 2016", <https://www.w3.org/Style/CSS20/history.html>
3. Allen Wirfs-Brock, Brendan Eich: "JavaScript: The First 20 Years", 2020, <https://zenodo.org/record/4960086>
4. Go, package html/template, <https://pkg.go.dev/html/template>
5. OWASP Cheat Sheet Series, "Password Storage Cheat Sheet", <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>
6. NIST Special Publication 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management", section "Passwords", <https://pages.nist.gov/800-63-4/sp800-63b/authenticators>
7. MDN Web Docs, "Set-Cookie header", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie>
8. SecurityWeek: "Web Tracking Cookies Meant to Protect Privacy: Inventor", <https://www.securityweek.com/web-tracking-cookies-meant-protect-privacy-inventor/>
9. Dick Hardt (editor): RFC 6749, "The OAuth 2.0 Authorization Framework", October 2012, <https://www.rfc-editor.org/rfc/rfc6749>
10. OpenID Foundation, "OpenID Connect Core 1.0", <https://openid.net/specs/openid-connect-core-1_0.html>
11. RFC 9700, "Best Current Practice for OAuth 2.0 Security", January 2025, <https://www.rfc-editor.org/rfc/rfc9700.html>
12. OWASP, Anton Dedov: "Slow Down Online Guessing Attacks with Device Cookies", <https://community.owasp.org/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies>
13. Go, package net/http, type `CrossOriginProtection`, <https://pkg.go.dev/net/http#CrossOriginProtection>
14. W3C, "Web Content Accessibility Guidelines (WCAG) 2.2", <https://www.w3.org/TR/WCAG22/>
15. WebAIM, "The WebAIM Million", report of 2026, <https://webaim.org/projects/million/>

Noor, the laundry room and apartment 14 are invented.
