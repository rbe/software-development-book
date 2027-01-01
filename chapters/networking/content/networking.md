# Networking: programs talk to each other

**Learning goal:** After this chapter you can make a web request by hand, explain every line of the answer and change an interface without breaking others.

**Prerequisites:** chapter @concurrency, with `aimeed` and its index, and chapter @operating-system. You need Go, Python, Rust with Cargo, `curl`, and for TLS also OpenSSL 3.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4, Rust 1.93.1, curl 8.18.0 and OpenSSL 3.5.5, the service also under systemd with the file `fence.conf`. On 1 January 2027, the programs also passed their tests on macOS and Windows, on Windows without the certificates of our own. Nobody has followed the steps there by hand. State: December 2026.

## A question goes on a journey: client and server

It is six in the morning, and Nadim's apartment has 14 degrees. The app that controls the heating says: "Something went wrong." Nadim restarts the phone, then the router, then the heating, and finally calls the hotline, where a recording says that all is well.

All three devices were fine. The app had asked a computer of the manufacturer, and that computer had shown an identity card that had expired at midnight. The app was right not to trust it. It only failed to say so.

Between a question and its answer lie several stations, and each one fails in its own way. "Something went wrong" is what a program says when it does not know which one it was, or keeps it to itself. This chapter goes through the stations one by one, with Aimee as the example. At the end, you can tell from the message where to look.

The program that asks is the **client**. The program that waits for questions and answers them is the **server**. The words name roles and not machines: both may run on the same computer, and a server that asks another one is a client there.

![Five stations in a row: client, name with DNS, connection with TCP and port, protection with TLS, service with HTTP. The answer goes back on the same connection. Below each station stands its error: could not resolve host, no connection or silence, certificate has expired, status 400 or 500 or half an answer.](../images/request.svg)
*Figure: Each station needs the one before it. So the message tells you how far the request came.*

In your own service, you are the hotline, so you have to find out which station is to blame. The same stations lie in front of every AI that you ask over a network. It answers late, in a different form or not at all, and generated programs like to assume that it always answers.

### Give Aimee a door

So far, `aimeed` listens to your keyboard. Now it gets a door for other programs. Start with your state from chapter @concurrency. Commit it, and make a branch, as in chapter @source-to-machine:

```console {os=all}
$ git commit -a -m "My state before the network"
$ git switch -c network
```

One small function you write yourself (15 minutes). The answers will come with the best note first, and with a line of each note that contains a wanted word. So the service has to know which words are wanted. For `terrace and not winter`, that is only `terrace`. Add this to the end of `query/words.go`:

```go
// Wanted returns the words of a query that a note should contain, without those after "not".
func Wanted(node Node) []string {
```

The rules: a word gives itself. `and` and `or` give the words of the left side, then those of the right side. Everything below a `not` gives nothing, and neither does a date. The tree has the types from chapter @query-language, so `Match` in `query/match.go` can be your model. Copy the test `query/wanted_test.go` from the folder `networking` of the repository [software-development-examples](https://github.com/rbe/software-development-examples), and go on until it is green:

```console {os=all}
$ go test -run Wanted ./query
```

<details>
<summary>Our version, for comparison</summary>

```go {file=query/words.go}
func Wanted(node Node) []string {
	switch n := node.(type) {
	case Word:
		return []string{n.Text}
	case And:
		return append(Wanted(n.Left), Wanted(n.Right)...)
	case Or:
		return append(Wanted(n.Left), Wanted(n.Right)...)
	}
	return nil
}
```

The three dots after a list hand over its entries one by one. `Not` and the dates have no case, so they end at `return nil`. Is this a forgotten case, as in chapter @query-language? Here "no words" is the right answer for them, but a new kind of node would go unnoticed.

</details>

Commit your function. Then copy the rest from the same folder: `api`, `folder`, `index`, `cmd`, `clients`, `trials` and `deploy`, with `Makefile` and `README.md`. Leave out `query`, where only your function was missing. Add three lines to your `.gitignore`: `/clients/show/target/`, `*.pem` and `*.key`.

```console {os=all}
$ git diff --stat
 .gitignore            |  3 +++
 Makefile              | 10 +++-----
 README.md             | 18 ++++++++++++--
 cmd/aimeed/main.go    | 65 +++++++++++++++++++++++++++------------------------
 deploy/aimeed.service |  2 +-
 deploy/fence.conf     |  5 +++-
 index/index.go        | 57 ++++++++++++++++++++++++++++++++++++++++----
 7 files changed, 114 insertions(+), 46 deletions(-)
```

Put your target `check` back into the `Makefile`. **What changed**, in reading order:

| File | What it does |
|---|---|
| `api/api.go` | new: turns requests into calls and results into answers |
| `folder/folder.go` | new: finds, reads and adds notes in a folder |
| `index/index.go` | can now put hits in order, with your `Wanted` |

Build and start it, and leave it running in its own terminal:

```console {os="Linux, macOS"}
$ make
$ AIMEE_NOTES=collection bin/aimeed
Watching collection: 40 notes
Indexed 40 notes in 1 ms, workers: 4
Listening on http://127.0.0.1:8080
```

In a second terminal, ask it something:

```console {os="Linux, macOS"}
$ curl -s 'http://127.0.0.1:8080/search?q=beer'
{"query":"beer","hits":[{"source":"2026-05-14-beer-garden.txt","title":"Beer garden by the river","score":0.1476,"excerpt":"Sat outside under the chestnut trees until ten. The food takes long, the view makes up for it. Cash only."}]}
```

`curl` sends a request and prints the answer. `-s` stops it from also printing its progress. The quotes are needed because `?` and `&` mean something to the shell.

**Windows:** Build with `go build -o bin/ ./cmd/aimeed`, and write `curl.exe` in place of `curl`.

## Addresses, ports and names (DNS)

`http://127.0.0.1:8080/search?q=beer` has four parts: how to talk (`http`), to which computer (`127.0.0.1`), to which program there (`8080`), and what you want (`/search?q=beer`).

Every device in a network has an **IP address**, and there are two kinds. In *IPv4* it consists of four numbers, for example `192.0.2.17`. That allows about four billion addresses, too few for all devices of the world. *IPv6* has much longer ones, for example `2001:db8::17`. Both are in use side by side, and many devices have one of each. Data is cut into packets, each packet carries the address of its destination, and the routers on the way pass it on.

`127.0.0.1` is special. It always means your own computer, and packets to it never leave the machine. This is called *loopback*. In IPv6, it is `::1`. A service on this address cannot be reached from outside, and that is why Aimee uses it. Whoever can reach the service can read all notes.

An address leads to a computer, but dozens of programs run there. The **port**, a number up to 65535, says which of them is meant. Look who is waiting at which one:

```console {os=Linux}
$ ss -tlnp
State  Recv-Q Send-Q Local Address:Port Peer Address:Port Process
LISTEN 0      4096       127.0.0.1:8080      0.0.0.0:*    users:(("aimeed",pid=14,fd=5))
```

Your machine will show more lines. If the address were `0.0.0.0:8080`, the door would be open to the whole network. A port belongs to one program at a time. Start `aimeed` a second time, and it says so:

```console {os="Linux, macOS"}
$ bin/aimeed
listen tcp 127.0.0.1:8080: bind: address already in use
```

The setting `AIMEE_PORT` chooses another one. There is no setting for the address: as long as there is no login, opening the door should take a change to the program.

The **Domain Name System** (DNS) is a directory that is spread over the whole world and leads from a name such as `www.example.org` to addresses. Your computer asks a server nearby. If that one does not know the answer, it asks its way through the tree of names, and then keeps the answer for as long as the owner of the name allows [1]. That is why a change of address reaches some people an hour later than others. `localhost` is a name too, for your own computer. It can lead to `127.0.0.1` and to `::1`. `aimeed` waits only at the first, so this chapter writes the number wherever it can.

Two stations, two messages. Predict which is which before you run them:

```console {os="Linux, macOS"}
$ curl -s -S http://aimee.invalid/
curl: (6) Could not resolve host: aimee.invalid
$ curl -s -S http://127.0.0.1:8099/
curl: (7) Failed to connect to 127.0.0.1 port 8099 after 0 ms: Could not connect to server
```

`-S` prints errors in spite of `-s`. In the first case, nobody knows the name. In the second, the computer is there and refuses at once, because no program waits at this port.

How you check all open doors of your computer is a subject of the chapter ["Network and Command Line"](https://github.com/rbe/security-book/blob/main/chapters/network-and-command-line/content/network-and-command-line.md) of the Security Book.

## TCP in brief

Packets get lost, overtake each other or arrive twice. No program wants to deal with that, so the operating system does. The **Transmission Control Protocol** (TCP) makes a reliable connection out of unreliable packets: it numbers the data, confirms what has arrived, sends again what is missing and hands over everything in the right order [2].

A **protocol** is an agreement about who says what, when and in which form. You can watch this one. `tcpdump` shows the packets that pass by, here on `lo`, the loopback. In a second terminal, run the `curl` command from above:

```console {os=Linux}
$ sudo tcpdump -i lo -n -q 'tcp port 8080'
```

We saw ten packets for this one small question. Shortened to what matters:

| Packet | Direction | Meaning |
|---|---|---|
| 1 to 3 | there, back, there | "Can we talk?" "Yes. Can you hear me?" "Yes." |
| 4, 5 | there, back | the request, 91 bytes, and its confirmation |
| 6, 7 | back, there | the answer, 368 bytes, and its confirmation |
| 8 to 10 | there, back, there | both say goodbye |

That the packets may get lost is no accident. When Robert Kahn wanted to connect several networks in the early 1970s, one rule was that no network had to change for it, and another that the boxes between them should remember nothing about the conversations passing through. So the two ends must see to it that everything arrives. In 1973, Kahn asked Vint Cerf to work out the details, and together they published the design in 1974. Later it was split in two: IP carries single packets, and TCP makes a reliable connection out of them [3]. Because the middle is so simple, everybody can invent something new at the ends without asking for permission. The web was one of these things.

Two things about TCP matter to programmers. The first three packets cost one full round trip before the first word of the question is sent. To another continent you can feel that, so good clients keep a connection open for the next question.

And TCP delivers a stream of bytes, without borders. If one side sends twice, the other may receive it in one piece, or in five. Where a message ends, the next protocol has to say.

Not every program wants all this. The **User Datagram Protocol** (UDP) adds little more than the ports to the single packets: no connection, no order, no second try [4]. That suits short questions such as those to the DNS, or a phone call, where a word that comes late is worse than a missing one.

## HTTP by hand

The **Hypertext Transfer Protocol** (HTTP) is the language of the web: one request, one answer. In version 1.1, both are lines of text, so you can write a request yourself. `nc` ("netcat") opens a TCP connection and sends whatever it gets:

```console {os="Linux, macOS"}
$ printf 'GET /search?q=beer HTTP/1.1\r\nHost: 127.0.0.1:8080\r\nConnection: close\r\n\r\n' | nc 127.0.0.1 8080
HTTP/1.1 200 OK
Cache-Control: no-store
Content-Type: application/json
Date: Tue, 29 Dec 2026 01:04:26 GMT
Content-Length: 234
Connection: close

{"query":"beer","hits":[{"source":"2026-05-14-beer-garden.txt", ...
```

No browser, no library: you have spoken with a web server in its own language. Each line ends with `\r\n`. Your request, line by line:

| Line | Meaning |
|---|---|
| `GET /search?q=beer HTTP/1.1` | the *method*, what you want, and the version |
| `Host: 127.0.0.1:8080` | which site you mean, because one server may hold many |
| `Connection: close` | hang up after the answer |
| (empty) | the request is complete |

And the answer:

| Line | Meaning |
|---|---|
| `HTTP/1.1 200 OK` | the *status*: it worked |
| `Cache-Control: no-store` | nobody on the way may keep a copy, because notes are private |
| `Content-Type: application/json` | what kind of data follows |
| `Date: ...` | when the server answered |
| `Content-Length: 234` | exactly 234 bytes follow. This is the border that TCP does not have |
| (empty) | now comes the content, called the *body* |

The lines between the first and the empty one are the *headers*. `curl -i` shows the headers of the answer, `curl -v` also those of the request. HTTP/2 and HTTP/3 pack the same things into a compact binary form. HTTP/3 also leaves TCP behind: it runs over *QUIC*, a newer protocol that is built on UDP and makes its own reliable streams, with the encryption included [5].

In the beginning, one line was enough. Tim Berners-Lee proposed the web at CERN in March 1989, so that scientists around the world could share information, and by the end of 1990 the first server and the first browser were running there [6]. In the HTTP of 1991, the request was the word `GET` and an address, and the answer was the page, without a status and without headers [7]. In 1993, CERN allowed everybody to use the web without a fee [6].

### The status says whose turn it is

Ask for something that does not work:

```console {os="Linux, macOS"}
$ curl -i 'http://127.0.0.1:8080/search?q=beer+and+and'
HTTP/1.1 400 Bad Request
...
{"error":"expected a word or a date, found \"and\"","position":10}
```

(A `+` in an address stands for a space.) The first digit of the status is the most useful one:

| Status | Whose turn is it? | Examples |
|---|---|---|
| 2xx | nobody's, it worked | `200 OK`, `201 Created` |
| 3xx | the client, to look elsewhere | `301 Moved Permanently` |
| 4xx | the client, to change the request | `400 Bad Request`, `404 Not Found` |
| 5xx | the server, to be repaired | `500 Internal Server Error` |

After a 4xx, the same request will fail again. After a 5xx, a second try may help.

### The server side

In Go, the standard library speaks HTTP. The package `api` says which function answers which request:

```go {file=api/api.go}
	mux := http.NewServeMux()
	mux.HandleFunc("GET /search", s.search)
	mux.HandleFunc("GET /notes/{name}", s.read)
	mux.HandleFunc("POST /notes", s.add)
	return mux
```

This is most of the search. After it, `send` writes the hits with status 200:

```go {file=api/api.go}
func (s server) search(w http.ResponseWriter, r *http.Request) {
	text := r.URL.Query().Get("q")
	node, err := query.Parse(text)
	var mistake *query.Error
	if errors.As(err, &mistake) {
		send(w, http.StatusBadRequest, Problem{mistake.Message, mistake.Position})
		return
	}
	hits, err := s.notes.Search(node)
	if err != nil {
		failed(w, err)
		return
	}
```

`r` is the request, `w` is where the answer goes. The parser from chapter @query-language does the checking, and its error becomes a 400. `failed` answers with a 500, writes the details into the log and tells the client only that something went wrong *in Aimee*. A client can do nothing with the path of a file, and an attacker can.

`s.notes` is an interface with three methods:

```go {file=api/api.go}
type Notes interface {
	Search(node query.Node) ([]Hit, error)           // the best first
	Get(name string) (Note, error)                   // fs.ErrNotExist if there is none
	Add(title, text string) (name string, err error) // never replaces a note
}
```

The package `api` knows HTTP and nothing about files. The package `folder` knows files and nothing about HTTP. Each request runs in a goroutine of its own, so many clients may ask at once, and the lock in the index has its use.

### The server forgets you

Ask twice, and the server does not know that it was you both times. Every request carries all that is needed to understand it. This is **statelessness**, and HTTP is defined that way [8]. Restart `aimeed` between two requests, and no client notices. Ten copies of it could share the work.

The price is that whoever wants to be recognized must say in every request who they are. How a login works in spite of this is the topic of chapter @login.

## TLS: who is listening?

Who could have read your question? Repeat the look at the packets, now with their content:

```console {os=Linux}
$ sudo tcpdump -i lo -n -A 'tcp port 8080'
...
GET /search?q=beer HTTP/1.1
Host: 127.0.0.1:8080
User-Agent: curl/8.18.0
```

On the loopback, only the administrator of your own computer can do this. On the way through the internet, everybody at every station can: whoever runs the wireless network in the café, the provider, and the owner of each router. They can also change what passes by, or answer in place of the server.

**Transport Layer Security** (TLS) puts itself between TCP and HTTP. (In HTTP/3, it is a part of QUIC.) HTTP over TLS is called HTTPS, and it usually lives at port 443. It promises three things, and each answers one question [9]:

| Question | Promise | Means |
|---|---|---|
| Can others read it? | confidentiality | encryption |
| Has somebody changed it? | integrity | a check value on each piece, which only the two sides can calculate |
| Am I talking to the right one? | authentication | signature and certificate |

### Encryption: one key for both, and how to agree on it

*Encryption* turns a text into something unreadable, and only those with the right key can turn it back. In the simple kind, both sides have the *same* key. It is fast and safe, and it has one problem: how does the key get to the other side when everybody is listening?

In 1976, Whitfield Diffie and Martin Hellman published an answer that sounds impossible: two strangers can agree on a secret in public [10]. You can try it with small numbers. `pow(5, 6, 23)` is 5 to the power of 6, and of that the remainder after division by 23. The numbers 5 and 23 are known to everybody:

```python
>>> pow(5, 6, 23)    # Aimee's secret is 6, and it sends 8
8
>>> pow(5, 15, 23)   # the client's secret is 15, and it sends 19
19
>>> pow(19, 6, 23)   # Aimee: 19 from the client, and its own secret
2
>>> pow(8, 15, 23)   # the client: 8 from Aimee, and its own secret
2
```

Only 8 and 19 travel over the network. Both sides arrive at 2, and the listener has 5, 23, 8 and 19 in hand. With numbers this small, trying all secrets takes no time. With the huge numbers of real programs, nobody knows a practical way back.

TLS does this anew for each connection and forgets the secrets afterwards. Somebody who records everything today and steals the server's key next year still cannot read it. Since large quantum computers could one day solve such puzzles, current programs add a second method that is meant to withstand them. In our test, `curl` and Go chose this mixture by themselves. It is called `X25519MLKEM768`.

### Signature and certificate: the right one at the other end

One gap is left. You have agreed on a secret, but with whom? An attacker in the middle could agree on one secret with you and on another with the server, and read everything in between.

For this, the server has another kind of key, a *pair*: a private one, which it never gives away, and a public one. A *signature* is a number calculated from a text with the private key. With the public key, anybody can check that it fits this text, and nobody can make one without the private key. At the start of each connection, the server signs what was exchanged so far. An attacker in the middle cannot do that.

But how do you know that the public key belongs to `example.org`? The server sends that along. A *certificate* is a short document that says "this public key belongs to this name, from this day to that day", signed by somebody else. That somebody is a *certificate authority*. Your system came with a list of authorities that it trusts, 112 of them on our test machine. Often there is one more in between: the authority on the list signs a second one, and that one signs the certificate for the server. This is a *chain*, and the client checks each link.

![Client and server exchange two halves of a key. From then on, everything is encrypted: the server sends its certificate and a signature with its private key. The client checks both or ends the connection. Then follow the request and the answer.](../images/tls.svg)
*Figure: Two messages are enough for a common secret. The request is sent only after the client knows with whom it shares that secret.*

What does an authority check before it signs? For the usual certificates, only that you control the name. Let's Encrypt, which issues them free of charge, asks you to put a certain file on the server or a certain entry into the DNS, and then looks whether it is there [11]. A program does this for you and repeats it in time. The validity is short and gets shorter: 90 days at present, 64 from February 2027, 45 from February 2028 [12]. Whoever renews by hand will one day forget it, as the makers of Nadim's heating did.

> **Remember:** A valid certificate proves that you are talking to the owner of this name, and that nobody else is reading along. It does not say that the owner is honest. A fraudster can get one for the fraudster's own name.

### Try all three failures

`aimeed` does not speak TLS, and it does not have to. In a real installation, a program in front of it often does that and hands on the request. Ours is `trials/front.go`, and its core is short:

```go {file=trials/front.go}
	proxy := httputil.NewSingleHostReverseProxy(aimeed)
	log.Fatal(http.ListenAndServeTLS("127.0.0.1:8443", "server.pem", "server.key", proxy))
```

No public authority signs a certificate for `localhost`, so you become an authority yourself. The script makes two pairs of keys, one for your authority and one for the server, and signs the second with the first:

```console {os=Linux}
$ sh trials/certificates.sh
$ openssl x509 -in server.pem -noout -subject -issuer -dates -ext subjectAltName
subject=CN=localhost
issuer=CN=Practice authority
notBefore=Dec 29 01:07:13 2026 GMT
notAfter=Jan 28 01:07:13 2027 GMT
X509v3 Subject Alternative Name:
    DNS:localhost
$ go run trials/front.go
```

The files ending in `.pem` are public. Those ending in `.key` are private, and `.gitignore` keeps them out of the repository. Leave `front.go` running next to `aimeed`. Predict what each of these three requests will say:

```console {os=Linux}
$ curl -4 -s -S 'https://localhost:8443/search?q=beer'
curl: (60) SSL certificate OpenSSL verify result: unable to get local issuer certificate (20)
$ curl -4 -s -S --cacert ca.pem 'https://localhost:8443/search?q=beer'
{"query":"beer","hits":[{"source":"2026-05-14-beer-garden.txt", ...
$ curl -4 -s -S --cacert ca.pem 'https://127.0.0.1:8443/search?q=beer'
curl: (60) SSL: no alternative certificate subject name matches target ipv4 address '127.0.0.1'
```

(After each error, `curl` adds some general advice, left out here. `localhost` can be both kinds of address, and `-4` makes `curl` use IPv4, where `front.go` waits.) First, nobody on your system's list has signed this. Then `--cacert` names your own authority, and it works. In the third case, the signature is good, but the certificate is for another name.

For the heating at six in the morning, make a certificate that ended long ago, and start `front.go` again:

```console {os=Linux}
$ sh trials/certificates.sh -not_before 20260101000000Z -not_after 20260201000000Z
$ curl -4 -s -S --cacert ca.pem 'https://localhost:8443/search?q=beer'
curl: (60) SSL certificate OpenSSL verify result: certificate has expired (10)
```

`curl -v` shows the whole beginning of a connection. Look once with `tcpdump -A` at port 8443 while a request passes. In our recording, neither `beer` nor `chestnut` occurred any more. One word was still readable: `localhost`. The client says at the beginning which name it wants, before there is a key. So an eavesdropper still learns who talks with whom, when, and roughly how much. The chapter ["Analyzing Network Traffic"](https://github.com/rbe/security-book/blob/main/chapters/traffic-analysis/content/traffic-analysis.md) of the Security Book looks at such recordings in detail.

### The option that switches it all off

Every tool has a switch that skips the check: `-k` in `curl`, `verify=False` in Python's library `requests`, `InsecureSkipVerify` in Go. The error message disappears, and with it the answer to the third question. The connection is still encrypted, perhaps with the attacker. Forums and AIs like to propose this, because it makes the message go away. Repair the certificate, or name your authority as above.

TLS protects the way and ends at its two ends. `front.go` sees all requests in plain text, and so does everybody who may look into the server.

## JSON and other formats

In memory, a hit is a struct: some bytes here, an address there. The other side has a different memory and perhaps a different language. **Serialization** turns data from memory into a sequence of bytes that can be sent or stored. The way back is *deserialization*.

The most common format for this on the web is **JSON**, the "JavaScript Object Notation". It has texts, numbers, `true` and `false`, `null`, lists in `[ ]`, and objects with named fields in `{ }` [13]. In Go, a mark on each field gives its name in JSON:

```go {file=api/api.go}
type Hit struct {
	Source  string  `json:"source"`
	Title   string  `json:"title"`
	Score   float64 `json:"score"`
	Excerpt string  `json:"excerpt"`
}
```

`json.NewEncoder(w).Encode(answer)` does the rest. Python reads the same bytes:

```python {file=clients/ask.py}
def search(query: str) -> list[str]:
    address = f"{SERVICE}/search?{urlencode({'q': query})}"
    with urlopen(address, timeout=3) as response:
        hits = json.load(response)["hits"]
    return [f"{hit['title']}: {hit['excerpt']}" for hit in hits]
```

`urlencode` takes care of spaces, umlauts and `&` in the query. Pasted in by hand, `Q&A` would become two parameters.

```console {os=all}
$ python3 clients/ask.py terrace not winter
Terrace boards: The boards of our terrace need oil. Two cans are enough. Not in the sun, or it gets sticky.
Café on the roof: The café on top of the library has a terrace with a view of the whole town. Closes at six.
```

The Rust program `show` names what it needs, and the library `serde` builds the reader from that:

```rust {file=clients/show/src/main.rs}
#[derive(Deserialize)]
struct Hit {
    source: String,
    title: String,
    score: f64,
}
```

```console {os="Linux, macOS"}
$ cargo build --manifest-path clients/show/Cargo.toml
$ curl -s 'http://127.0.0.1:8080/search?q=terrace' | clients/show/target/debug/show
0.247 Terrace in winter (2026-01-25-winter-terrace.txt)
0.247 Terrace boards (2026-05-23-terrace-boards.txt)
0.108 Café on the roof (2026-06-11-roof-cafe.txt)
```

None of the three knows what the others are written in. What gets lost on the way is the type. JSON has no date, so a date travels as text. It has one kind of number, and beyond 2 to the power of 53 not every program reads the same whole number [13]. Data from outside is only a claim until your program has checked it.

JSON can be read by people, and pays for that with length. CSV is good for tables and knows no nesting. XML is older and more complicated, and you meet it in documents and in interfaces of large companies. Binary formats such as Protocol Buffers are compact, but unreadable without the description of the fields.

## Design an API: REST

What `aimeed` offers to other programs is an **API**, an "application programming interface": the agreed way in which one program uses another. The functions of a library are one too. Over a network, you know less about those who use it: neither who they are nor when they will update.

In 2000, Roy Fielding, who also worked on HTTP itself, described the style of the web in a dissertation and called it **REST**, "representational state transfer" [14]. The idea in practice: everything the service offers is a *resource* with an address of its own, a few methods work on all of them, and each request stands for itself. In Aimee:

| Request | Meaning |
|---|---|
| `GET /notes/2026-05-14-beer-garden.txt` | give me this note |
| `POST /notes` | here is a new note, find a name for it |
| `GET /search?q=beer` | give me the hits for this query |

The nouns are in the address, the verb is the method. With addresses such as `/getNote?id=5`, every action would need a name of its own that the client must look up. Fielding's description goes further, and most interfaces that call themselves REST, ours included, follow only this part of it.

The methods come with promises [15], and programs rely on them:

| Method | Changes something? | Sent twice, what happens? |
|---|---|---|
| `GET` | no | nothing |
| `PUT` (put this here) | yes | the same as once |
| `DELETE` | yes | the same as once |
| `POST` | yes | perhaps two of them |

A browser may fetch an address in advance. With a `GET /delete?...`, that deletes something nobody wanted to delete.

Stop `aimeed`, and start it with your own notes: `bin/aimeed`. Then store one:

```console {os="Linux, macOS"}
$ curl -i -H 'Content-Type: application/json' -d '{"title": "Ladder", "text": "In the shed, behind the bicycles."}' http://127.0.0.1:8080/notes
HTTP/1.1 201 Created
Cache-Control: no-store
Content-Type: application/json
Location: /notes/2026-12-29-ladder.txt
...
{"name":"2026-12-29-ladder.txt"}
```

`-d` adds a body and turns the request into a `POST`. `Location` says where the new note is. Send the same line again and predict the name. It is `2026-12-29-ladder-2.txt`. If the answer to the first request had been lost, you would now have two ladders.

### Trust no request

The other end is no longer your own keyboard. So a request gets a limit:

```go {file=api/api.go}
	var note struct{ Title, Text string }
	err := json.NewDecoder(http.MaxBytesReader(w, r.Body, maxBody)).Decode(&note)
	var tooLarge *http.MaxBytesError
	if errors.As(err, &tooLarge) {
		send(w, http.StatusRequestEntityTooLarge, Problem{Error: "a note may have up to 64 KB"})
		return
	}
```

Without `MaxBytesReader`, somebody could send a body that never ends, until the memory is full. A search returns at most 100 hits for the same reason.

The name of a note is looked up in the index and never used as a path. A request for `/notes/..%2F..%2Fetc%2Fpasswd`, in which `%2F` is a hidden `/`, gets a 404. Try it.

And two clients may send the same title at the same moment, the gap from the exercise in chapter @concurrency:

```go {file=folder/folder.go}
	file, err := os.OpenFile(path, os.O_WRONLY|os.O_CREATE|os.O_EXCL, 0o644)
	if err != nil {
		return err
	}
```

`O_EXCL` makes "is it there?" and "create it" one step in the kernel, like Python's mode `"x"`. If the name is taken, `Add` tries the next number.

> **Careful:** The loopback keeps other computers out, but not the programs on yours. Your browser is one of them, and it runs code from strangers. That is why `aimeed` refuses a note that does not come as `application/json`: a form on a foreign web page cannot send this type. It is one bolt, and the complete lock comes in chapter @login.

If you run the service under systemd, `fence.conf` has changed: it now allows connections on your own computer, and writing to `/srv/aimee`. The user `aimee` also needs the right to write there, with `sudo chmod g+w /srv/aimee`.

## Change an API without breaking others

You want to rename `title` to `heading`. In your own program, the compiler shows you every place. Over the network, there is no compiler. A change after which old clients still work is **backward compatible**.

`trials/moody.py` stands in for `aimeed` on port 8081 and plays the changed service. With `extra` it sends an additional field `date`, with `renamed` it calls the title `heading`:

```console {os="Linux, macOS"}
$ python3 trials/moody.py extra
```

In the other terminal, ask with three old clients. The third is `trials/titles.go`, which reads the source and the title:

```console {os="Linux, macOS"}
$ AIMEE_SERVICE=http://127.0.0.1:8081 python3 clients/ask.py beer
$ curl -s 'http://127.0.0.1:8081/search?q=beer' | clients/show/target/debug/show
$ curl -s 'http://127.0.0.1:8081/search?q=beer' | go run trials/titles.go
```

Then stop it with Ctrl and C, start it with `renamed`, and ask again. Write down your six predictions first.

| Client | `extra` | `renamed` |
|---|---|---|
| Python | works | `I do not understand the answer: KeyError('title')` |
| Rust | works | `Error: Error("missing field ...", ...)` |
| Go | works | prints `""` as the title, without any error |

A new field disturbs nobody, because all three ignore what they do not know. A missing one breaks everybody, and Go does it silently: a field that is not in the JSON keeps its zero value. If empty is not a possible value, check for it.

| Change | Old clients |
|---|---|
| add a field to an answer | work, if they ignore unknown fields |
| add an *optional* parameter to a request | work |
| rename or remove a field | break |
| text instead of a number | break, or calculate nonsense |
| same name, new meaning | work and are wrong, the worst case |

So how do you rename a field? In three steps. Send `title` *and* `heading`. Wait until all clients use the new one, for which you must know them or look into your log. Then remove the old one.

If that is not possible, there is **API versioning**: the old and the new form exist side by side, for example `/v1/search` and `/v2/search`, until a date on which the old one ends. Until then you test both. Aimee goes without a version for now, because all its clients lie in the same repository.

> **Remember:** Whatever others can see of your interface, somebody will rely on. Publish little, and only add to it.

An AI that writes the change finds every use in your repository. The script on somebody else's computer it does not see.

## Timeouts and errors: when nobody answers

An error message is good news. The bad case is silence:

```console {os="Linux, macOS"}
$ python3 trials/moody.py silent
```

This one accepts the connection and never answers:

```console {os="Linux, macOS"}
$ AIMEE_SERVICE=http://127.0.0.1:8081 python3 clients/ask.py beer
No complete answer within 3 seconds.
```

The three seconds come from `timeout=3` in the call of `urlopen`. A **timeout** is the longest time that a program will wait before it gives up. Now the counter-check. Remove `, timeout=3` and run it again. We stopped our attempt after a minute, and it was still waiting. When you check generated code, look for this first: every call over a network needs a limit.

From the client's side, a dead server, a slow one and a cut cable look the same. You cannot know whether your request arrived. For a `GET`, try again. For a `POST`, look first whether the note is there.

Wait longer than a slow answer usually takes, and shorter than the patience of the person in front of it. Python's limit counts for each single wait, so a server that sends one byte every two seconds can still hold you for hours. `curl --max-time 3` counts the whole request.

The server needs limits too. A client that connects and says nothing costs memory and an open file, and somebody can open thousands of them on purpose:

```go {file=api/serve.go}
	server := &http.Server{
		Handler:           handler,
		ReadHeaderTimeout: 5 * time.Second,  // for the lines before the empty one
		ReadTimeout:       10 * time.Second, // for the whole request
		WriteTimeout:      10 * time.Second, // for the work and the answer
		IdleTimeout:       time.Minute,      // between two requests
		MaxHeaderBytes:    16 << 10,
	}
```

The simple call `http.ListenAndServe(address, handler)`, which many examples show, sets none of these times, and then there are none [16].

A client should also say *which* station failed. `ask.py` does it with one branch for each:

```python {file=clients/ask.py}
    except HTTPError as error:
        sys.exit(f"Aimee refuses, status {error.code}: {error.read().decode()}")
    except TimeoutError:
        sys.exit("No complete answer within 3 seconds.")
    except (OSError, HTTPException) as error:
        sys.exit(f"The connection failed: {error}")
    except (ValueError, KeyError) as error:
        sys.exit(f"I do not understand the answer: {error!r}")
```

That is four sentences where Nadim got one.

When `aimeed` is stopped, it accepts no new requests, waits at most five seconds for those under way, and ends.

## Exercise: hang up in the middle of an answer

### Part A: read a conversation (15 minutes)

Start `aimeed` with the collection. Record what is said, with `curl -v` on all systems, or with `sudo tcpdump -i lo -n -A 'tcp port 8080'` on Linux. Ask for the note `2026-05-14-beer-garden.txt`, for a note that does not exist, and then send `curl -i -X DELETE` for the first one. Before each request, write down the status you expect. Then explain every line of the answers.

### Part B: say nothing (5 minutes)

Run `time nc -d 127.0.0.1 8080` with `aimeed`. `-d` sends nothing at all. What happens, and after how many seconds? Which line of the program is responsible?

### Part C: stop the service in the middle (15 minutes)

`python3 trials/moody.py half` sends the headers and a part of the body, and then nothing more. Predict for `curl -i`, for `ask.py` and for `show`: what does each one print if you stop `moody.py` with Ctrl and C one second after the request? And what if you do not stop it? How can `curl` know that something is missing, although the status was `200`?

### Part D: on your own (30 minutes)

Give each hit a new field `date`, with the date of the note, and leave it out if there is none. `query.DateOf` finds it. Prove two things: the new field arrives, and the three old clients still work. Add a line to `api/api_test.go` or `folder/folder_test.go` that would notice if somebody renamed `source`. There is no solution for this part.

<details>
<summary>Hints for the solution</summary>

**Part A.** 200, 404 and 405. The last one, `Method Not Allowed`, comes with the header `Allow: GET, HEAD`. Go's library writes it, because `api.go` names only `GET` for this address. (`HEAD` asks for the headers alone.) The body of this answer is plain text and not JSON: `Content-Type` says so, and a client should look there before it reads.

**Part B.** After five seconds, the server closes the connection, and `nc` ends. The line is `ReadHeaderTimeout`.

**Part C.** If you stop it:

```console {os="Linux, macOS"}
$ curl -s -S -i 'http://127.0.0.1:8081/search?q=beer'
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 138

{"query":"beer","hits":[{"source":"2026-05-14-beer-garden.txt","title":"Beer g
curl: (18) end of response with 60 bytes missing
$ AIMEE_SERVICE=http://127.0.0.1:8081 python3 clients/ask.py beer
The connection failed: IncompleteRead(78 bytes read, 60 more expected)
```

`Content-Length` announced 138 bytes. The status was sent long before anybody could know how it ends, so `200` means only that it began well. `show` sees what `curl` passed on, and reports `EOF while parsing a string`. If you do not stop it, `ask.py` gives up after three seconds, and `curl` waits until you lose patience.

</details>

### How to check your solution

- Part A: for each line of the three answers, you can say who needs it and for what.
- Part B: the time you measured fits the number in `api/serve.go`. Counter-check: change it to two seconds, build, and measure again.
- Part C: with a complete answer, for example from `moody.py extra`, `curl` ends without a message, and `echo $?` prints 0. With the half one, it prints 18.
- Part D: `make test` is green. If you rename `source` in `api.go`, it is red.

## Summary

- A request passes several stations: name, connection, protection, service. The message tells you how far it came.
- An address leads to a computer, a port to a program. `127.0.0.1` cannot be reached from outside.
- TCP makes a reliable stream, UDP sends single packets without a promise. HTTP puts requests and answers into it, and the first digit of the status says whose turn it is.
- TLS answers three questions: can others read it, has it been changed, am I talking to the right one? The third needs a certificate, and switching off its check gives the answer away.
- Serialization turns data into bytes. Check what arrives.
- Adding to an API is safe, renaming and removing is not.
- Every wait gets a limit, on both sides.

Around noon, the manufacturer renewed the certificate, and the heating started without Nadim's help. The next version of the app says: "Our server cannot prove its identity. Your heating is fine." It is still cold, but nobody restarts the router.

### Review questions

1. `curl` reports "Could not connect to server" at once. What do you know about the name, the computer and the program?
2. A colleague gets `certificate verify failed` and solves it with `verify=False`. What does the program no longer know?
3. Your `POST` runs into a timeout. Why is it risky to send it again, and why is that no problem with `GET`?
4. An AI changes `"score": 0.25` to `"score": "25 %"`, and all tests in the repository are green. What do you ask before you accept it?

<details>
<summary>Answers</summary>

1. The name was found, and the computer is there and refuses. No program waits at this port. If the computer were gone or a firewall swallowed the packets, there would be silence and then a timeout.
2. With whom it is talking. The connection is encrypted, but somebody in the middle could hold the other end.
3. The first one may have arrived, and only its answer was lost. A second `POST` could then store the note twice. `GET` changes nothing, so the second one does no harm.
4. Who else reads this field? The type has changed, so clients outside the repository will break. A new field beside the old one would be safe.

</details>

### New terms

client, server, protocol, IP address, port, DNS, TCP, UDP, HTTP, statelessness, TLS, serialization, JSON, API, REST, backward compatibility, API versioning, timeout. Short explanations are in the glossary (chapter @glossary).

### What comes next

Two notes that arrive together no longer overwrite each other. But pull the plug between creating the file and writing the text, and an empty note remains. At every start, `aimeed` reads all notes again, and two changes that belong together have no way to say so. Chapter @databases deals with programs that make and keep such promises.

## Sources {-}

1. Paul Mockapetris: RFC 1034, "Domain names - concepts and facilities", 1987, <https://www.rfc-editor.org/rfc/rfc1034>
2. RFC 9293, "Transmission Control Protocol (TCP)", 2022, <https://www.rfc-editor.org/rfc/rfc9293>
3. Barry M. Leiner, Vinton G. Cerf, Robert E. Kahn and others: "A Brief History of the Internet", Internet Society, <https://www.internetsociety.org/internet/history-internet/brief-history-internet/>
4. Jon Postel: RFC 768, "User Datagram Protocol", 1980, <https://datatracker.ietf.org/doc/html/rfc768>
5. Mike Bishop (editor): RFC 9114, "HTTP/3", 2022, <https://www.rfc-editor.org/rfc/inline-errata/rfc9114.html>
6. CERN, "A short history of the Web", <https://home.cern/science/computing/the-birth-of-the-web/short-history-web/>
7. Tim Berners-Lee: "The Original HTTP as defined in 1991", <https://www.w3.org/hypertext/WWW/Protocols/HTTP/AsImplemented.html>
8. RFC 9110, "HTTP Semantics", 2022, section 3.3, <https://www.rfc-editor.org/rfc/rfc9110.html>
9. Eric Rescorla: RFC 9846, "The Transport Layer Security (TLS) Protocol Version 1.3", July 2026, <https://www.rfc-editor.org/rfc/rfc9846.html>
10. Whitfield Diffie, Martin E. Hellman: "New Directions in Cryptography", IEEE Transactions on Information Theory, volume 22, number 6, November 1976, <https://ee.stanford.edu/~hellman/publications/24.pdf>
11. Let's Encrypt, "How It Works", <https://letsencrypt.org/how-it-works/>
12. Let's Encrypt, "From 90 to 45", 2 December 2025, <https://letsencrypt.org/2025/12/02/from-90-to-45>
13. Tim Bray (editor): RFC 8259, "The JavaScript Object Notation (JSON) Data Interchange Format", 2017, <https://www.rfc-editor.org/rfc/rfc8259>
14. Roy Thomas Fielding: "Architectural Styles and the Design of Network-based Software Architectures", dissertation, University of California, Irvine, 2000, chapter 5, <https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style>
15. MDN Web Docs, "HTTP request methods", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods>
16. Go, package net/http, type `Server`, <https://pkg.go.dev/net/http#Server>

Nadim, the heating and its app are invented.
