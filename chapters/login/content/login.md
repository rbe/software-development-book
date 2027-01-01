# Login and its attacks

**Learning goal:** After this chapter you can explain what a login proves and what a session is, send a login through another service and check its proof, and show with your own Aimee that four common attacks fail.

**Prerequisites:** chapters @networking, for TLS and certificates, @data-structures, for the cryptographic hash, and @web-application, with your state from there. You need Go, `make`, `curl` and a browser.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, go-oidc 3.22.0, curl 8.18.0 and SQLite through Go. The pages were tried in Chromium 159, with mouse, with the keyboard alone and without JavaScript, also over HTTPS behind the program `front.go` of chapter @networking, and checked with axe-core 4.14.1. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. A real identity provider and other browsers were not tried out. State: December 2026.

## A boat for somebody who cannot swim: who is there?

Kofi's rowing club has a page for booking boats. You choose your name from a list, and from then on you are this person. For two years that was enough, since everybody knows everybody.

In May, the four-seater is taken every Sunday until October, in the name of the treasurer. The treasurer is 81, cannot swim and has never sat in a boat. The page has done nothing wrong. It wrote down what it was told.

Aimee is in the same position. It answers everybody who reaches it, and only the loopback address keeps the number of those small. Before a second person may use it, it has to ask who is there, remember the answer for a while, and not be fooled. None of this can be seen on the finished page: a login that lets everybody in looks exactly like one that works, and an AI hands you either with the same friendly words. So in this chapter you will attack your own.

### Aimee gets a door

Commit your work from chapter @web-application, make a branch, and copy the content of the folder `login` of the repository [software-development-examples](https://github.com/rbe/software-development-examples) over your `aimee`, all but the folder `query`. Put your target `check` back into the `Makefile`. Two old files have to go, because `web_test.go` now does the work of the first and `trials/stranger.go` that of the second:

```console {os=all}
$ git switch -c login
$ git rm web/note_test.go trials/neighbor.go
$ git diff --stat
```

**What changed.** Six new files hold the login. Read them in this order:

| File | What it does |
|---|---|
| `store/schema.go` (18 new lines), `store/users.go` | a third migration adds three tables: users, tokens, and accounts at other services |
| `web/login.go`, `web/password.go` | the page for the login, the session, the hash of a password |
| `web/web.go` | puts a guard called `members` in front of pages and interface |
| `web/other.go`, `web/limit.go` | the login through another service, and the limit on attempts |
| `cmd/aimeed/user.go` | the command that makes a user |

`make` fetches four more libraries. The first start brings your `aimee.db` to the new schema, so make a copy of it before, as in chapter @databases. Then make a user:

```console {os="Linux, macOS"}
$ make
$ bin/aimeed user noor
Password for noor, at least 15 characters:
noor can log in now.
$ AIMEE_NOTES=collection bin/aimeed
```

What you type as a password stays invisible. In this chapter it is `correct horse battery staple`. Open <http://127.0.0.1:8080>, and instead of the search you get the login:

```go {file=web/web.go}
	mux.Handle("GET /{$}", s.members(s.search, toLogin))
	mux.Handle("GET /note/{name}", s.members(s.note, toLogin))
	mux.Handle("GET /new", s.members(s.newNote, toLogin))
	mux.Handle("POST /new", s.members(s.add, toLogin))
```

`members` lets only users in who are logged in and sends the others to `toLogin`. The routes `/search` and `/notes` of the JSON interface have the same guard in front, with an error instead of a page. If you forget it there, the page asks for a password, and `curl` gets everything without one.

**Windows:** Build with `go build -o bin/ ./cmd/aimeed`.

## Login, sessions and cookies

Two questions are often mixed up. **Authentication** asks who you are. **Authorization** asks what you may do. A login answers the first. In Aimee, the second still has a short answer: whoever is logged in may see everything. Notes that belong to one person come in chapter @secure-programs.

### The password

The database must be able to check a password without knowing it, because databases get stolen. The cryptographic hash function from chapter @data-structures helps: from the hash there is no way back. But a thief can guess, and the usual hash functions are built for speed. On our machine, one SHA-256 took 0.0001 ms. *Argon2id* is slow on purpose and also fills memory, which makes many guesses at once expensive. With the smallest values that OWASP recommends [1], one guess took 27 ms, a quarter of a million times as long:

```go {file=web/password.go}
func Hash(password string) string {
	salt := make([]byte, 16)
	rand.Read(salt) // never fails
	key := argon2.IDKey([]byte(password), salt, rounds, memory, lanes, 32)
```

The *salt* is a random value that is stored next to the hash. It makes two equal passwords look different, so a thief has to attack each one separately. The minimum of 15 characters follows NIST, the American institute for standards, which asks for that length where the password is the only proof, and forbids rules such as "at least one digit" [2]. NIST also wants a comparison with a list of known passwords. Aimee does not have that yet.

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

| Setting | Effect [3] |
|---|---|
| `HttpOnly` | JavaScript cannot read the cookie |
| `Secure` | the browser sends it only over HTTPS |
| `SameSite=Lax` | a form on a foreign site is sent without it, a link from there with it |

On your own computer, Aimee speaks plain HTTP, so `Secure` is off. With the setting `AIMEE_ADDRESS=https://...`, it is on, and the name becomes `__Host-session`. Browsers accept such a name only over HTTPS and only from this very host.

The database stores a hash of the ticket. Here the fast SHA-256 is enough, since nobody guesses 128 random bits. `POST /logout` deletes the row, and from then on even a copied cookie is worthless.

A program such as `ask.py` needs a ticket too. It takes it from the variable `AIMEE_SESSION`.

Lou Montulli invented the cookie at Netscape in 1994, so that a website could remember a visitor between two clicks. That advertising companies would follow people with it from site to site was not the plan. "It was not intended to be so", Montulli says today [4]. Think of that when you build something that recognizes people: somebody else will find a second use for it.

## Login through another service: OAuth 2.0 and OpenID Connect

You know the button "Log in with ...". Another service, the *identity provider*, checks the password and tells the application who has come. How can it do that without giving the password away?

### The way as a whole

Think of the club again. Kofi wants to know who is standing at the boathouse, and does not want to keep passwords. The town hall knows everybody in town. So Kofi does this:

1. Kofi sends you to the town hall with a slip of paper: "From the rowing club. Please send this person back."
2. At the town hall, you show your passport. Kofi is not there and never sees it.
3. The town hall gives you a slip with a number and sends you back to the boathouse.
4. You give Kofi the number. It proves nothing, for you could have written it yourself.
5. Kofi calls the town hall: "This is the rowing club. Who belongs to this number?"
6. The town hall answers with a signed letter: "For the rowing club: this is person 248289." The number is now used up.

Now Kofi knows who you are, and it is still Kofi who decides whether you get a boat.

Put Aimee in Kofi's place, the provider in that of the town hall, and your browser in yours, since it does the walking. This is the whole protocol. The rest of the section shows the same six steps as real requests, and what can go wrong at each of them. If you get lost, come back to this list.

| In the story | In the standard |
|---|---|
| the slip with a number | the *code* |
| the call from the boathouse | the request to `/token` |
| the signed letter | the *ID token* |

### Two standards, one on top of the other

It began with another problem. A print shop wants to fetch your photos from another website. You could give it your password. Then it could also read your mail, for as long as it likes, and would keep the password somewhere. **OAuth 2.0**, a standard from 2012, gives the shop *limited* access in place of the password [5]: an *access token*, a ticket for certain things and a certain time.

That is authorization. An access token says "the bearer may fetch photos" and not who the bearer is. **OpenID Connect** puts the login on top of it, a "simple identity layer" in the words of the standard [6]. It adds an *ID token*, a signed statement: "I, this provider, say that this person has logged in, for this application."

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
*Figure: The browser carries only a code. The proof goes straight from server to server. Step 7 is Aimee's own: it begins a session.*

Log in with your password and press "Connect my account at localhost:9000", then "I am Noor". Now read what the provider has printed. When it started, Aimee had asked for its description:

```text
GET /.well-known/openid-configuration
```

The answer lists the provider's addresses and leads to its public keys. Then the browser arrived (steps 1 and 2 in the figure). This is one line, broken up here:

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

`scope` says what Aimee wants to know: with `openid`, only who it is. `redirect_uri` is the way back. The provider compares it character by character with the registered one [7]. Otherwise a stranger could have your code sent to an address of the stranger's own.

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

`sub`, the *subject*, is the person's number at this provider. It is never given to anybody else [6]. So Aimee remembers `iss` and `sub` together, and no mail address, because an address can pass to another person.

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

They overlap, and today's recommendation is to use PKCE even where the application has a secret [7].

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

OWASP describes a third way, "device cookies" [8]. After a successful login, the browser gets a second cookie that lasts a year. It opens nothing. It only says "Noor has logged in here before":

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

Two attacks abuse the trust between a browser and a page. The program `trials/stranger.go` has both. Try them only against your own Aimee.

### XSS: a note that is a program

**Cross-site scripting** (XSS) means that a stranger's text arrives in your page as HTML and runs there as a program. Its first page is **faulty on purpose**. It pastes the query into its HTML:

```go {file=trials/stranger.go}
		fmt.Fprintf(w, "<h1>You searched for %s</h1>", r.FormValue("q"))
```

Start it with `go run trials/stranger.go`, predict what happens, and open this address:

```text
http://localhost:8082/echo?q=<script>alert("I am in")</script>
```

The browser cannot know that the script came from the address and not from the programmer. It runs with all rights of the page. In Aimee, it could read all notes and send new ones. It is SQL injection with another victim, and the cure is the same: a value must stay a value.

In Go, `html/template` does it, the package that fills Aimee's pages. Save the same text as a note in Aimee, and the server sends:

```html
<p class="text">&lt;script&gt;alert(&#34;I am in&#34;)&lt;/script&gt;</p>
```

`&lt;` stands for the character `<`, which begins a tag no longer. In JavaScript, `textContent` does the same. Its neighbor `innerHTML` reads the text as HTML, and it is the word to look for in generated frontend code.

Should one place slip through, there is a second net. `guard` now puts another header on every answer, the *Content Security Policy*:

```go {file=web/web.go}
	policy := "default-src 'none'; style-src 'self'; script-src 'self'; connect-src 'self'; " +
		"base-uri 'none'; frame-ancestors 'none'; form-action 'self'"
```

`script-src 'self'` allows only scripts from files of Aimee itself. When we smuggled `<img src=x onerror="alert(1)">` into the page through `innerHTML`, Chromium refused to run it. `HttpOnly` helps too: the script cannot carry the session cookie away.

### CSRF: a foreign page with your cookie

**Cross-site request forgery** (CSRF) needs no fault in your HTML. The same-origin policy keeps a foreign page from reading your notes, but not from sending something. It contains a form that leads to *your* application, and your browser politely adds your cookie. Open <http://127.0.0.1:8082/prize> while you are logged in to Aimee, and collect your prize. The form behind the button wants to store a note, "Pay the stranger". You see:

```text
cross-origin request detected from Sec-Fetch-Site header
```

Browsers say in the header `Sec-Fetch-Site` where a request comes from, and no page can change that. Go's library compares it, for every method except `GET`, `HEAD` and `OPTIONS` [9]. That is the line in `web.go` that you have had since chapter @web-application. It stands in front of all routes:

```go {file=web/web.go}
	return s.guard(http.NewCrossOriginProtection().Handler(mux)), nil
```

It follows that a `GET` must never change anything. That is why Aimee's logout is a form and no link.

Does `SameSite=Lax` not do this already? Only partly. For cookies, a *site* is the name without the port, so the prize page on port 8082 of `127.0.0.1` counts as the same site as Aimee. The exercise lets you see it. The chapter ["Untrusted Input and Cookies"](https://github.com/rbe/security-book/blob/main/chapters/untrusted-input/content/untrusted-input.md) of the Security Book tries XSS and CSRF with every protection switched on and off.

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

- Authentication asks who you are, authorization what you may do.
- A password is stored as a slow hash with a salt. A session lasts from login to logout, and a random ticket in a cookie stands for it: protect it like a password, and make it end.
- OAuth 2.0 gives limited access without a password. OpenID Connect adds a signed statement about who has logged in. Check signature, issuer, audience, expiry and nonce, and decide yourself who may enter.
- Slow down guessing in such a way that a stranger cannot lock out the owner.
- Foreign text stays text, a `GET` changes nothing, and requests from other sites are refused.
- The interface for programs needs the same guard as the pages.

The rowing club has passwords now. The four-seater is free on Sundays, except for one: the treasurer logged in, looked at the page for the first time, and booked it. Kofi has put out a life jacket.

### Review questions

1. Why does the database store Argon2id hashes for passwords, but plain SHA-256 for session tickets?
2. In the login through another service, the browser brings a code. Why is it not enough to accept the ID token from the browser right away, and save the call from server to server?
3. An application accepts every ID token with a valid signature of the provider. What does an attacker need to log in as you?
4. Why does locking an account after five wrong passwords help an attacker?
5. An assistant builds a link `/delete?id=5` for deleting a note and says that the check against foreign sites protects it. Is that right?

<details>
<summary>Answers</summary>

1. People choose passwords that can be guessed, so each guess must be expensive. A ticket of 128 random bits cannot be guessed, and it is checked with every request, so it should be cheap.
2. What comes through the browser can be seen and changed on the way, and ends up in its history. With the code, only Aimee gets the token, because only Aimee has the client secret and the `code_verifier`. A stolen code alone is worthless.
3. A token that the same provider issued about you for another application, for example one that the attacker runs. The check of `aud` stops this.
4. It gives strangers a switch with which they can lock out the owner. The attacker does not get in, but neither do you.
5. No. The check does not look at `GET`, because a `GET` should change nothing. A foreign page only has to contain the link, or a picture with this address. Deleting needs a `POST`.

</details>

### New terms

authentication, authorization, session, cookie, OAuth 2.0, OpenID Connect, rate limiting, cross-site scripting, cross-site request forgery. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee now knows who is there, and you have tried to break in yourself. Strangers can no longer use it. Whether your friends can is another question, and no test in Go answers it. Chapter @usability shows how to find out.

## Sources {-}

1. OWASP Cheat Sheet Series, "Password Storage Cheat Sheet", <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>
2. NIST Special Publication 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management", section "Passwords", <https://pages.nist.gov/800-63-4/sp800-63b/authenticators>
3. MDN Web Docs, "Set-Cookie header", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie>
4. SecurityWeek: "Web Tracking Cookies Meant to Protect Privacy: Inventor", <https://www.securityweek.com/web-tracking-cookies-meant-protect-privacy-inventor/>
5. Dick Hardt (editor): RFC 6749, "The OAuth 2.0 Authorization Framework", October 2012, <https://www.rfc-editor.org/rfc/rfc6749>
6. OpenID Foundation, "OpenID Connect Core 1.0", <https://openid.net/specs/openid-connect-core-1_0.html>
7. RFC 9700, "Best Current Practice for OAuth 2.0 Security", January 2025, <https://www.rfc-editor.org/rfc/rfc9700.html>
8. OWASP, Anton Dedov: "Slow Down Online Guessing Attacks with Device Cookies", <https://community.owasp.org/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies>
9. Go, package net/http, type `CrossOriginProtection`, <https://pkg.go.dev/net/http#CrossOriginProtection>

Kofi, the treasurer and the rowing club are invented.
