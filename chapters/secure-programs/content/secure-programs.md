# Security: programs that withstand attacks

**Learning goal:** After this chapter you can draw up a threat model for your own program and show a test for every threat, and choose between hash, encryption and signature with reasons.

**Prerequisites:** chapters @login and @other-peoples-code. Start with your state from chapter @other-peoples-code. You need Go, `make`, `curl` and `sqlite3`, and Python and Rust for [the sections on cryptography](#encryption-keep-it-unreadable).

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Python 3.14.4 with cryptography 51.0.1, Rust 1.93.1 with ed25519-dalek 3.0.0, and SQLite. The lines for systemd are taken from its manual and were not tried out, and neither were the online service for known passwords and part D of the exercise. On 1 January 2027, the programs also passed their tests on macOS and Windows, on Windows without the look into the environment of a process. Nobody has followed the steps there by hand. State: December 2026.

## Somebody else's note: a first hole

Juna and Tilda share a flat, and since autumn an Aimee, too. Each has a login of their own. Tilda turns sixty in March, and Juna is planning a party. The guest list, the cake and the lie about the theater tickets are in Aimee, because Juna keeps everything there. One evening Tilda wonders whether their own name is in any note, and searches for "Tilda".

Nobody has broken in. No password was stolen, and no rule was violated, because there is none. Aimee asks at the door who you are and then never again.

Try it before you change anything. Play both people, with a practice database, in your present state of Aimee:

```console {os="Linux, macOS"}
$ export AIMEE_DB=practice.db
$ bin/aimeed user juna
$ bin/aimeed user tilda
$ AIMEE_NOTES=collection bin/aimeed
```

Juna's password is `correct horse battery staple`, Tilda's is `passwordpassword`. (Yes. We will come to that.) In a second terminal, both log in, and Juna writes a note:

```console {os="Linux, macOS"}
$ A=http://127.0.0.1:8080
$ curl -s -c juna.cookies -d name=juna --data-urlencode 'password=correct horse battery staple' $A/login
$ curl -s -c tilda.cookies -d name=tilda -d password=passwordpassword $A/login
$ curl -s -b juna.cookies -H 'Content-Type: application/json' -d '{"title":"Party for Tilda","text":"14 March, terrace. Not a word to Tilda."}' $A/notes
{"name":"2026-12-29-party-for-tilda.txt"}
```

The name begins with today's date, so yours differs. Now be Tilda. What will these three requests answer? Write it down first.

```console {os="Linux, macOS"}
$ N=2026-12-29-party-for-tilda.txt
$ curl -s -b tilda.cookies "$A/search?q=tilda"
{"query":"tilda","hits":[{"source":"2026-12-29-party-for-tilda.txt","title":"Party for Tilda", ...
$ curl -s -b tilda.cookies $A/notes/$N
{"name":"2026-12-29-party-for-tilda.txt","title":"Party for Tilda","text":"14 March, terrace. Not a word to Tilda."}
$ curl -s -b tilda.cookies -X POST $A/note/$N/delete
$ curl -s -b juna.cookies $A/notes/$N
{"error":"there is no note with this name"}
```

Tilda found it, read it and deleted it. Bring it back as Tilda with `curl -s -b tilda.cookies -X POST $A/undo`, because we still need it.

This is the most common kind of hole there is. OWASP, an open community for the security of web applications, puts it in first place on its list of 2025 and writes that some form of it was found in all the applications tested [1]. It has nothing to do with clever attackers. Somebody changes a name in the address bar.

Such a hole does not show. If you are the only user, you are always logged in as yourself, and no security team looks at your program after you. If an AI wrote it, the page is there, the login is there, and all tests are green. Nothing on the screen says what nobody has asked for.

> **Careful:** Everything in this chapter is aimed at your own Aimee on your own computer. On programs of other people, you need permission first, in writing, also for harmless attempts. The chapter ["What You May Test"](https://github.com/rbe/security-book/blob/main/chapters/permission/content/permission.md) of the Security Book explains what is at stake.

## Threat model: four questions to your program

Where else are holes? You could go through the code and look for something suspicious. You would find what you already know. A **threat model** is an ordered answer to the question what can go wrong. Adam Shostack wrote a whole book about it in 2014, and what remained of it in daily use are four questions [2]:

1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Did we do a good job?

For Aimee, the first answer is short: notes of several people, their passwords, a few keys, and the doors through which data gets in. For the second one, "hackers" is no answer, because nothing follows from it. Write sentences with four parts: *who* uses *which weakness* to reach *what*, and *what harm* follows. "Tilda has a login, puts the name of Juna's note into the address, and reads it. The surprise is gone." Such a sentence contains its own repair, and even the test.

The third question has more than one answer. You can repair the weakness, leave out the function, hand the risk to somebody else, or accept it. Accepting is allowed if it is written down. Aimee does not protect against whoever administers the computer, for example, because that person can read every file.

The fourth question is the one that makes the model useful to a programmer: *for every threat, a test that fails when the protection is gone*. Here are four of the thirteen lines of `docs/threats.md`, shortened. You will get the file in a moment:

| Somebody | wants to | What stands in the way | Test |
|---|---|---|---|
| without a login | read or change notes | a guard in front of every page | `TestNothingWithoutLogin` |
| with a login | open or delete somebody else's note by its name | every question carries the owner | `TestNobodyReachesSomebodyElsesNote` |
| with a login | learn from numbers what others have | counts are per owner | `TestContract` |
| who writes a note | run code in a reader's browser | templates | `TestForeignCodeIsOnlyText` |

Many of the tests existed before, from the chapters that built the protection. When we filled in the table, some fields in the last column stayed empty at first. You will see these holes in this chapter.

Which line comes first? The one where little effort causes much harm. How to weigh that is the topic of the chapter ["Assessing Risks"](https://github.com/rbe/security-book/blob/main/chapters/risks/content/risks.md) of the Security Book. And look at the table again whenever a new door opens: in part III, an AI model will read the notes.

## Trust boundaries

Where do you look for the "who"? Draw the program, and draw a line around everything that you control yourself. This line is the **trust boundary**: whatever crosses it is only a claim until somebody has checked it.

![Aimee inside a dashed frame. Six senders stand outside: browser and programs, the folder of notes, a file to import, another website, another device and the login service. Each arrow ends at a check on the frame. Below, inside, are the core and the database.](../images/trust.svg)
*Figure: The checks stand on the line, because there the data is still in one place. Behind it, everybody relies on them.*

You know most of these checks: the size of a form, the origin of a request, the signature of an ID token, the fence around the PDF library. The drawing helps with the arrow that you would have forgotten. Ours was the folder. "The folder is on my own computer", so nobody had asked what might lie in it.

### A link that leads out

On a server, `aimeed` runs under an account of its own, and several people may put files into its folder. On Linux and macOS, a file can be a *link*, a signpost to another place on the disk. Try it, still in your old state. Stop `aimeed`, and then:

```console {os="Linux, macOS"}
$ mkdir post
$ echo "Gate code, for practice only" > private.txt
$ ln -s ../private.txt post/boat.txt
$ AIMEE_DB=post.db AIMEE_NOTES=post bin/aimeed
Watching post: 1 notes
Stored in post.db: 1 notes, after 0 ms
```

`private.txt` is outside of the folder, and now it is a note. Whoever may write into the folder could read everything that `aimeed` may read, although they may not read it themselves. The program lends out its rights without noticing.

Now for the repair. Commit, make a branch, copy the content of the folder `secure-programs` from [software-development-examples](https://github.com/rbe/software-development-examples) over your `aimee`, and look (section @copy-a-new-state-and-keep-your-own):

```console {os=all}
$ git switch -c owners
$ git diff --stat
...
 core/ports.go                |  26 +--
...
 33 files changed, 718 insertions(+), 336 deletions(-)
```

It is the widest change so far, and most of it is one idea in many places. **What changed**, in reading order:

| File | What it does |
|---|---|
| `docs/threats.md` | new: who could do what, and the test for each threat |
| `core/ports.go` | every question to the notes now names an owner |
| `store/sqlite/schema.go`, `store/sqlite/search.go` | the owner in the database, and in every search |
| `reader/reader.go` | reads files only inside the folder |

At its next start, `aimeed` brings your `aimee.db` to the new schema, so copy that file before, as in chapter @databases. Then build with `make`. The repair for the link is in `reader/reader.go`. It opens the folder once, with `os.OpenRoot`. A file opened through such a root cannot lie outside of it, whatever links and dots are in the way [3]:

```go {file=reader/reader.go}
	d := document.Start(name)
	var data []byte
	if err == nil {
		data, err = root.ReadFile(name)
	}
```

Repeat the attempt with a new database, and add an honest note as a counter-check. (`noor` can be any user. [The next section](#access-control-who-may-do-what) says why there must be one now.)

```console {os="Linux, macOS"}
$ export AIMEE_DB=post2.db
$ bin/aimeed user noor
$ echo "The boat is in the shed." > post/shed.txt
$ AIMEE_NOTES=post bin/aimeed
Watching post: 2 notes
They belong to noor
Skipped: openat boat.txt: path escapes from parent
Stored in post2.db: 1 notes, after 0 ms
```

## Access control: who may do what

**Access control** decides for every request who may do what with which thing. There are three questions in this sentence, and Aimee has answered only the first one so far. The login says *who*. The routes say *what*. The *which* was missing.

Every note now has an owner. That is one new column in the database. The more interesting question is where the check belongs. In the page that shows a note? Then it also has to be in the JSON interface, in the deletion, in the search, and in every door that somebody will add next year. Whoever forgets it once has the hole again.

So the owner goes to the place through which all doors lead, and it becomes a value that nobody can leave out:

```go {file=core/ports.go}
// Owner is the number of the person to whom a note belongs. Every question and every change names one.
// The zero value is nobody: it finds nothing.
type Owner int64
```

A type of its own, so that nobody hands over any other number by mistake. It stands first in every method through which the core asks for notes, for example in the search:

```go {file=core/ports.go}
	Matches(owner Owner, node query.Node) (Matches, error)
```

After this change, the compiler works for you. It refuses each call that names no owner, and you follow its list from file to file until it is quiet: core, both stores, interface, pages. In SQLite, the owner becomes part of the question itself:

```go {file=store/sqlite/search.go}
	err := s.db.QueryRow("SELECT title, text FROM documents WHERE owner = ? AND name = ?", owner, name).
		Scan(&note.Title, &note.Text)
```

The alternative would be to fetch the note first and compare afterwards. Then somebody else's text would already be in your program, and an `if` that you forget would send it out.

In the search, the owner meets a condition that the user has written. Look at the brackets:

```go {file=store/sqlite/search.go}
	rows, err := tx.Query("SELECT id, name, title, text FROM documents WHERE owner = ? AND ("+condition+")",
		append([]any{owner}, values...)...)
```

`AND` binds more tightly than `OR`. Without the brackets, `owner = 2 AND cake OR party` would mean "my notes with cake, and everybody's notes with party". `toSQL` puts brackets around every `OR` already. These here cost two characters and do not rely on that.

### Whose folder is it?

Notes from the browser belong to whoever is logged in. The folder of notes needs an owner too, and its files do not say who that is. If there is only one user, the answer is clear. If there are several, Aimee does not guess:

```console {os="Linux, macOS"}
$ export AIMEE_DB=practice.db
$ AIMEE_NOTES=collection bin/aimeed
Watching collection: 40 notes
AIMEE_OWNER must say which user the folder of notes belongs to
$ AIMEE_OWNER=juna AIMEE_NOTES=collection bin/aimeed
Watching collection: 40 notes
They belong to juna
Stored in practice.db: 41 notes, after 1 ms
```

Refusing in case of doubt is called *deny by default*. It annoys the administrator once, at the start. Guessing would have given forty notes to the wrong person, silently. The notes from before have no owner in the database, and until this start nobody can see them. Then they go to Juna.

`aimee-sync` stays as it is, without owners. It exchanges a folder, and a folder belongs to one person. For Tilda's notes on two devices, Tilda needs a folder and a key of their own. Decision record 5 says so, because somebody will ask.

### The attempt again

Tilda's cookie is still valid. The same three requests as before, and one more:

```console {os="Linux, macOS"}
$ curl -s -b tilda.cookies "$A/search?q=tilda"
{"query":"tilda","hits":[]}
$ curl -s -b tilda.cookies $A/notes/$N
{"error":"there is no note with this name"}
$ curl -s -b tilda.cookies -X POST $A/note/$N/delete
There is no note with this name.
$ curl -s -b tilda.cookies $A/notes/nothing.txt
{"error":"there is no note with this name"}
$ curl -s -b juna.cookies $A/notes/$N
{"name":"2026-12-29-party-for-tilda.txt","title":"Party for Tilda", ...
```

The last line is the counter-check. A program that shows nothing to anybody would pass the first four just as well.

Why "there is no note" and not "this note is not yours"? Because the second answer says that it exists. `2026-12-29-party-for-tilda.txt` tells the whole story without being opened. For the same reason, two people may now use the same name for a note. Otherwise Tilda's own note "Party for Tilda" would have been stored under `...-tilda-2.txt`, and the 2 would have given Juna away.

### What the numbers give away

One leak is left that no page shows. The score of a hit depends on how many notes there are, and in how many of them the word occurs (chapter @algorithms). If Aimee counted *all* notes, Tilda could write a note with the single word "party" and search for it. From the score, Tilda could calculate whether somebody else has written about a party. Such a path, on which information leaves the program as a by-product, is called a **side channel**.

So the numbers have to be per owner as well. The test for it needs no list of forbidden numbers. It compares two worlds: in one Noor is alone, in the other Ben has notes too. *Noor must not be able to tell the difference*:

```go {file=store/storetest/storetest.go}
		want, err1 := alone.Matches(noor, node)
		got, err2 := shared.Matches(noor, node)
```

This is done for 300 random queries, and everything must be equal, to the last number. Does it notice a small fault? Break one character in `store/sqlite/search.go`: in the text `sharesOfWord`, turn `owner = ?` into `owner >= ?`. The hits stay right, only the counting now includes others:

```console {os=all}
$ go test ./store/sqlite
--- FAIL: TestContract (0.15s)
    --- FAIL: TestContract/others_change_nothing (0.01s)
        storetest.go:255: (terrace and since:2026-01): with ben 3 found, 5 documents, map[terrace:8]; alone 3, 5, map[terrace:3]
```

Your query will be another one. Undo the change.

> **Remember:** Check in one place that everybody has to pass, take the owner from the login and never from the request, and test each door with a second user.

There is an entry with this name, A01, in the chapter ["Web Applications and OWASP"](https://github.com/rbe/security-book/blob/main/chapters/owasp/content/owasp.md) of the Security Book, along with the nine other kinds of holes on the list.

## Storing passwords

Now to Tilda's password. In chapter @login, `login.Hash` turned it into something that can be checked and not read back. This is the first of three tools that are often confused, so once more in order.

A **password hash** is the result of a one-way calculation that is slow on purpose. At the login, Aimee calculates it again and compares. Nobody has to be able to read the password, so nothing in the database can be turned back into it. That is why a password is *hashed* and not encrypted: what is encrypted can be decrypted, and whoever steals the database will look for the key as well.

A thief can still guess. The two brakes are in the stored text itself. Each `$` separates two parts:

```text
$argon2id$v=19$m=19456,t=2,p=1$SALT$KEY
```

`m` is the memory for one attempt in KiB, `t` the number of passes, `p` the number of lanes. These are the smallest values that OWASP recommends [4]. The *salt* is random and not secret. Because of it, two people with the same password have different hashes, and a table calculated in advance is useless. What do the brakes achieve?

```console {os=all}
$ go test -run none -bench . ./login
BenchmarkArgon2id-4   	      56	  21584192 ns/op
BenchmarkSHA256-4     	11900572	       101.7 ns/op
```

One guess takes 21.6 ms in place of 0.0001 ms. A list of a million passwords takes a tenth of a second with SHA-256, and six hours with Argon2id, for *each* user, on our machine. That is time to notice the theft and change the passwords.

It does not help Tilda. Nobody starts guessing at random. A thief begins with a list of what other people have used, and 100,000 attempts take 36 minutes. NIST, the American institute for standards, therefore demands two things besides a length of 15 characters: a comparison with a list of passwords that are common, to be expected or already stolen, and *no* rules such as "at least one digit" [5]. Chapter @login left the list open. Here it is:

```go {file=login/known.go}
func Known(user, password string) bool {
	password = strings.ToLower(password)
	if slices.Contains(strings.Fields(known), password) {
		return true
	}
	rest := strings.ReplaceAll(password, "aimee", "")
	if user != "" {
		rest = strings.ReplaceAll(rest, strings.ToLower(user), "")
	}
	return utf8.RuneCountInString(rest) < 8 // little more than the names
}
```

`known` holds 89 entries of at least 15 characters, taken from a collection of the 100,000 passwords found most often in stolen lists [6]. We left out what looked like real names. Predict which of the two attempts succeeds:

```console {os="Linux, macOS"}
$ bin/aimeed user tilda
Password for tilda, at least 15 characters: passwordpassword
this password is on a list that attackers try first
$ bin/aimeed user tilda
Password for tilda, at least 15 characters: tilda sails when it rains
tilda can log in now.
```

(What you type stays invisible.) The change also ends all of Tilda's sessions, so log in again as Tilda with the new password before you go on.

Our list is tiny. A service on the internet, Have I Been Pwned, knows far more stolen passwords, and you can ask it without giving yours away: you send the first five characters of its SHA-1 hash, get all endings that belong to them, and compare at home [7]. By the way, our `correct horse battery staple` comes from a well-known comic. It is good for a book and bad for everything else.

## Encryption: keep it unreadable

Argon2id protects the passwords. And the notes? In the old state, the database could be read by every account on the computer (`-rw-r--r--`). That was another hole, and `sqlite.Open` closes it: only its own account may open the file now, and the test looks at the files that SQLite puts beside it as well. But a copy of the file carries no such rights with it. Stop `aimeed`, make a backup, and look into it like somebody who has found the USB stick:

```console {os="Linux, macOS"}
$ umask 077
$ sqlite3 practice.db ".backup copy.db"
$ grep -a -o 'Not a word to Tilda' copy.db | head -n 1
Not a word to Tilda
```

(`umask 077` makes new files in this terminal private.) No password was needed. **Encryption** turns data into something unreadable that can be turned back only with the right key. If both sides use the same key, it is called *symmetric*, and that is the kind for files. You do not invent the method, and you do not put it together from parts either. Take a library that offers one finished box. In Python, `Fernet` from the library `cryptography` is such a box:

```python {file=parts/backup.py}
        case ["lock", name, key]:
            box = Fernet(Path(key).read_bytes())
            write_private(Path(name + ".locked"), box.encrypt(Path(name).read_bytes()))
```

```console {os="Linux, macOS"}
$ python3 -m venv venv
$ venv/bin/pip install cryptography
$ mkdir secrets
$ venv/bin/python parts/backup.py new secrets/backup.key
$ venv/bin/python parts/backup.py lock copy.db secrets/backup.key
$ grep -a -c 'Not a word to Tilda' copy.db.locked
0
```

If the first line fails on Ubuntu, `sudo apt install python3-venv` helps. On Windows, write `python` for `python3`, and `venv\Scripts` where you read `venv/bin`.

Now the counter-check: `open copy.db.locked secrets/backup.key` writes `copy.db.opened`, and `cmp copy.db copy.db.opened` finds no difference. With another key, or after a change to the file, you get `wrong key, or changed`. The second half of this message is not self-evident. Simple encryption hides the content but does not notice when somebody turns over bits in it. `Fernet` adds a check value, so that nothing can be read *or* altered without the key [8]. Look for the word *authenticated* when you choose a method. An AI that writes encryption for you with a "mode" and an "IV" by hand has given you parts and left the assembly to you.

Do honest people need this? In 1991, Phil Zimmermann answered with a question: why do you not send all your letters on postcards? Because envelopes are normal, nobody who uses one is suspicious [9]. In the same year, Zimmermann gave away PGP, a program with which everybody could encrypt their mail, and was investigated for three years, because strong encryption counted as a good that must not be exported from the United States. In 1996, the case was dropped [10]. That you may use this library today without asking anybody is not a matter of course.

### Where does the key live?

Encryption makes a big secret small. Forty notes became 44 characters of key, and those now have to lie somewhere:

| Where the key is | Protects against | Does not protect against |
|---|---|---|
| next to the encrypted file | nothing | everybody who finds both |
| on the server, the copy elsewhere | loss or theft of the copy | somebody on the server |
| in your password manager, and on paper in a drawer | both of the above | a fire, if there is only one drawer |

The rule is to keep key and data apart [11], and a key that is lost is as good as a shredder. So write down where it is, and open a backup from time to time.

Should Aimee then encrypt the notes in the database as well? It searches in them, so it needs the key all day long, on the same computer. Whoever takes over `aimeed` would have both. What helps against a stolen computer is the encryption of the whole disk, which every system offers. This is data *at rest*. On the way, TLS does the same job (chapter @networking), and `aimee-sync` refuses to send its key without it.

## Digital signatures and certificates: who sent this?

Birk, a friend, would like to have an Aimee too. Juna builds it and sends `bin/aimeed` by mail. How does Birk know that it is Juna's program?

A checksum beside it does not help: whoever swaps the program swaps the number as well. A common secret, like the key of `aimee-sync`, has another limit. Everybody who can check with it can also produce with it. In a dispute it only says "one of us".

A **digital signature** separates the two. It needs a *key pair*, two numbers that belong together. With the *private* key, only Juna can sign. With the *public* key, everybody can check, and it is of no use for signing. `parts/sign` does this in Rust, with the library `ed25519-dalek`. The method is called *Ed25519*. Its keys have 32 bytes and its signatures 64 [12]. This is the check:

```rust {file=parts/sign/src/main.rs}
fn check(file: &str, name: &str) -> Result<(), Box<dyn Error>> {
    let public: [u8; 32] = fs::read(format!("{name}.pub"))?[..].try_into()?;
    let signature = Signature::from_slice(&fs::read(format!("{file}.sig"))?)?;
    let fits = VerifyingKey::from_bytes(&public)?.verify_strict(&fs::read(file)?, &signature);
    if fits.is_err() {
        return Err(format!("{file}: changed, or not signed by {name}").into());
    }
    println!("{file}: signed by {name}, unchanged");
    Ok(())
}
```

That a key can be public sounds like a contradiction. Whitfield Diffie and Martin Hellman had the idea in 1976 (chapter @networking), and in 1977 Ron Rivest, Adi Shamir and Leonard Adleman found a calculation that does it: *RSA*. Two large prime numbers are quickly multiplied, but nobody knows a fast way back from the product to the two. Their paper has signatures in its title, even before encryption [13]. Ed25519 is based on another calculation with the same property: easy in one direction, hopeless in the other.

Juna makes a pair and signs. A stranger does the same with a pair of their own:

```console {os="Linux, macOS"}
$ cargo build --release --manifest-path parts/sign/Cargo.toml
$ cp parts/sign/target/release/sign bin/
$ bin/sign new juna
$ bin/sign sign bin/aimeed juna
$ bin/sign check bin/aimeed juna
bin/aimeed: signed by juna, unchanged
$ bin/sign new stranger
$ bin/sign sign bin/aimeed stranger
$ bin/sign check bin/aimeed juna
Error: "bin/aimeed: changed, or not signed by juna"
```

The stranger has replaced the signature, and it does not fit Juna's public key. `juna.key` never leaves the computer, and `.gitignore` keeps it out of the repository. The program is not secret in all this. A signature hides nothing.

### Certificates: whose key is this?

One question remains, and no calculation answers it: is `juna.pub` really from Juna? If it came in the same mail as the program, the stranger could have swapped all three. Birk needs it by another way once, for example read aloud over the phone.

A browser cannot phone every website. It gets a **certificate**: a statement "this public key belongs to this name, from this day to that day", signed by an authority whose own public key the system already has. You made one in chapter @networking and saw it refused. `parts/certificate.go` checks five of them the way a browser does. Before you start it, guess the last line. An honest authority has issued a certificate to somebody who has registered the name `aimee-login.example`, in order to catch passwords there:

```console {os=all}
$ go run parts/certificate.go
aimee.example, day 1: valid
aimee.example, day 1: x509: certificate is valid for print-shop.example, not aimee.example
aimee.example, day 91: x509: certificate has expired or is not yet valid: ...
aimee.example, day 1: x509: certificate signed by unknown authority
aimee-login.example, day 1: valid
```

It is valid, and rightly so. The name belongs to the applicant, and the authority promises no more than that.

| A valid certificate proves | It does not prove |
|---|---|
| this key belongs to this name | that the name is the one you meant |
| an authority on your list has checked that | that its owner is honest |
| it was in force on this day | that the server has no holes |

### Hash, encryption or signature?

| The question | The tool | Who has a key |
|---|---|---|
| Is this the right password? | password hash, slow and with salt | nobody |
| Did the file arrive undamaged? | hash, such as SHA-256 | nobody |
| Who may read this? | encryption | everybody who may read |
| Who wrote this, and is it unchanged? | digital signature | one signs, all can check |
| Whose public key is this? | certificate | the authority signs |

Ask first what somebody might do to you, and then take the tool. Encrypting a program that everybody may have protects nobody, and signing a diary does not close it. Both can be combined: TLS uses all of them within the first second. The chapter ["Understanding and Using Cryptography"](https://github.com/rbe/security-book/blob/main/chapters/cryptography/content/cryptography.md) of the Security Book goes on from here, to mail and to keys that you can touch. Certificates for your own services are in ["Keys and Certificates in Operation"](https://github.com/rbe/security-book/blob/main/chapters/keys-and-certificates/content/keys-and-certificates.md).

## Keeping secrets out of the code

A **secret** is something short that gives power to whoever has it: a password, a key, the session in a cookie. Aimee has two that a program needs without a person typing them, `AIMEE_SYNC_KEY` and `AIMEE_OIDC_SECRET`. Not in the source code: there, everybody has them who has the repository, and every finished program, too. Until now they were in environment variables. Who can read along? Start the exchange as in chapter @distributed-systems, and look into the process on Linux:

```console {os=Linux}
$ export AIMEE_NOTES=post AIMEE_DEVICE=workshop
$ AIMEE_SYNC_KEY="practice key, only for this book" bin/aimee-sync serve &
Waiting on http://127.0.0.1:8070
$ tr '\0' '\n' < /proc/$!/environ | grep SYNC
AIMEE_SYNC_KEY=practice key, only for this book
$ kill $!
```

**macOS:** There is no `/proc`. `ps -E -ww -o command= -p $!` shows the environment behind the command.

`$!` is the number of the program started last. The environment is not public: only the same account and the administrator can read it. But each program that is started from there inherits it by default [14], and error reports like to include it. So both programs now also accept the name of a *file*:

```go {file=secret/secret.go}
	path := os.Getenv(name + "_FILE")
	if path == "" {
		return os.Getenv(name), nil
	}
	content, err := os.ReadFile(path)
```

```console {os=Linux}
$ echo "practice key, only for this book" > secrets/sync.key
$ AIMEE_SYNC_KEY_FILE=secrets/sync.key bin/aimee-sync serve &
Waiting on http://127.0.0.1:8070
$ tr '\0' '\n' < /proc/$!/environ | grep SYNC
AIMEE_SYNC_KEY_FILE=secrets/sync.key
$ kill $!
```

What is visible now is a path. The rights on the file decide who gets further. Under systemd, `LoadCredential=` goes one step further: the file belongs to the administrator, and only this one service gets a copy, for as long as it runs [14]. `deploy/aimeed.service` has the lines ready, as comments. The chapter ["Scripts of Your Own That Give Nothing Away"](https://github.com/rbe/security-book/blob/main/chapters/own-scripts/content/own-scripts.md) of the Security Book compares more places.

Has a secret got into Git, a log or a chat with an AI? Then *make a new one first*, and clean up afterwards. Deleting the line does not help, because the old version is in the history (chapter @versions) and on every computer that has fetched it. So choose secrets that can be exchanged: one for each purpose, with few rights, and with a note of where it is used.

There is a quieter kind of leak. The deleted note that you can bring back stayed in the memory of `aimeed` until it stopped, perhaps for months. Now it is forgotten at the logout. Ask of every private thing not only who can read it, but also how long it is there.

## Reporting and fixing holes

Aimee will have more holes. What counts is what happens then. Suppose somebody writes to you: "With a link in the folder, I can read other files." You would be glad to get this mail and not to read it in a forum. So say where to write to. That is what the file `SECURITY.md` in the repository is for, and on a website `/.well-known/security.txt`, whose lines `Contact` and `Expires` are required [15]:

```text
Contact: mailto:security@aimee.example
Expires: 2027-06-30T00:00:00Z
```

The usual agreement is **coordinated disclosure**: the finder reports in private, you repair, and the details become public once the repair is out. Often the finder sets a deadline, and 90 days is a common one [16]. If you are the finder, the same holds in reverse. Stop when you know that the hole exists, look at nobody's data, and do not ask for money.

When a report arrives:

1. **Answer** on the same day if you can, even if it is only "Thank you, I am looking into it."
2. **Reproduce it as a test** that fails. Without it, you do not know later whether the repair works.
3. **Look for its relatives.** After the link in the folder, we searched for all places that open a file. `aimee-sync` already used a root, and `aimee-import` and `aimee-query` run with the rights of the person who starts them, so they lend out nothing.
4. **Repair at the root.** One owner in the core is worth more than an `if` in every page.
5. **Publish and say it plainly:** which versions, what was possible, what people have to do. Change keys that could have been seen.
6. **Add a line to the threat model.**

An AI can help with the third point. Give it the threat model and one door, and ask: "Which of these threats are not stopped here? Name the line." You will get true findings and invented ones. The judge is the test that you write for each.

That such arrangements exist at all goes back to a night in 1988. On 2 November, Robert Tappan Morris, a student at Cornell, let a program loose that copied itself from computer to computer. It used a buffer overflow like the one in chapter @memory, an open test door in a mail program, and weak passwords. It infected the same machines again and again until they stood still [17]. Often 6,000 computers are named. That number began as an estimate that a tenth of the machines at one university were infected, which somebody then applied to the whole Internet. In the same month, a central office for such emergencies was founded, CERT [18]. All three holes are still on today's lists.

## Exercise: a door too many

Somebody, perhaps an AI, has added a function to Aimee: `/export` sends all notes that match a query as one text. It is in `parts/export/export.go`. It asks for a login, uses the core as intended, and works.

**Part A: install it and attack (20 minutes).** Work on a branch. In `web/web.go`, add `"example.org/aimee/parts/export"` to the imports, and above the line `programs := api.New(aimee)`:

```go
	mux.Handle("GET /export", s.members(func(w http.ResponseWriter, r *http.Request, _ login.User) {
		export.Export(aimee)(w, r)
	}, toLogin))
```

Build with `make` and start `AIMEE_OWNER=juna AIMEE_NOTES=collection bin/aimeed` with `practice.db`. Read `export.go`, and as Tilda get the party note with `curl`. Write the sentence for the threat model.

**Part B: close it (25 minutes).** Repair it so that no request can name an owner. Repeat the attempt. As a counter-check, Tilda exports a note of their own. Then write the test, in `web/owner_test.go`, and see it fail with the old version.

**Part C: one byte (15 minutes).** Write a text file, sign it with `bin/sign`, and check it. Change one byte with an editor and check again. Then answer: with the signature broken, what do you know about the text, and what do you not know?

**Part D: your own program (30 minutes).** Take something you have written yourself, or ask an AI for a small program with a login. Answer the four questions on one page, with at least five threats. For each one, write down the name of a test, or "accepted" with a reason. Write one of the tests that are missing.

<details>
<summary>Hints for the solution</summary>

**Part A.** `curl -s -b tilda.cookies "$A/export?owner=1&q=party"`. Juna is user 1. "Somebody with a login puts another number into the address and gets all notes of that person." The compiler could not help: the owner is named, only by the wrong side. In the route, the `_` in place of the user is the clue. Somebody knows who is there and does not care.

**Part B.** Give `Export` the owner as a second value, delete the lines that read `number`, and hand over the user from the login:

```go
	mux.Handle("GET /export", s.members(func(w http.ResponseWriter, r *http.Request, user login.User) {
		export.Export(aimee, core.Owner(user.ID))(w, r)
	}, toLogin))
```

Tilda's request with `owner=1` now gets an answer without the party. The parameter is ignored. In the test, add these lines after the loop over the doors. They fail in the old version, because `noor` is user 1 there:

```go
	_, body = get(t, other, address+"/export?owner=1&q=ladder")
	if strings.Contains(body, "shed") {
		t.Error("ben exports a note of noor")
	}
```

**Part C.** `Error: "letter.txt: changed, or not signed by juna"`. You know that this text and this signature do not belong together under this key. You do not know who changed what, whether it was on purpose, or what stood there before.

**Part D.** Go through the arrows of your drawing. If every threat begins with "a hacker", you are missing the people with a login.

</details>

### How to check your solution

- Before the repair, `/export?owner=1&q=party` shows Tilda the party. Afterwards it does not, with any number.
- Juna still exports the party note, and Tilda their own.
- Your test is red with the old `export.go` and green with the new one.
- `git diff` after switching back to your main branch shows nothing of `/export`.

## Summary

- A login says who you are. What you may do with which thing is a second question, and it needs a test with two users.
- A threat model is four questions and a table. Each line ends with a test or with a decision to live with it.
- Check at the trust boundary, and put the owner into every question, so that forgetting it does not compile.
- Names, numbers and error messages talk too.
- Hash passwords slowly, encrypt what must stay unreadable, sign what must stay genuine. A certificate ties a key to a name, and not to an honest person.
- Keep keys apart from the data and secrets out of the code, and be able to exchange them.
- Say where holes can be reported.

Tilda had read the note, of course. On 14 March, Tilda opened the door to the terrace and was so astonished that Juna believes to this day that the repair came in time.

### Review questions

1. All tests of an application are green, and every page needs a login. Why can everybody still read everything?
2. Why does Aimee answer "there is no note with this name" when the note exists?
3. Somebody suggests encrypting the passwords in the database, "because encryption is safer than a hash". What do you answer?
4. A backup is encrypted, and the key is in the same folder. Against whom does this help?
5. A website has a valid certificate. What do you know, and what do you not know?
6. An AI has put a real key into a file, and you have deleted the line and committed again. What is left to do?

<details>
<summary>Answers</summary>

1. The tests know only one user. Whoever is logged in passes every check that exists, and the check for the owner is missing. Only a test with a second user shows it.
2. A different answer would confirm that the note exists, and the name alone can say a lot.
3. What is encrypted can be read again with the key, and the key has to be where the program is. Checking a password does not need reading it. A slow hash with salt is the right tool.
4. Against nobody who gets the folder. Keep the key somewhere else, and twice.
5. The key belongs to the owner of this name, an authority has checked that, and the connection is private. You do not know whether it is the name you meant, or whether the owner is honest.
6. Make a new key and switch the old one off, at once. The old one is in the history and in every copy. Then find out where it was used.

</details>

### New terms

threat model, trust boundary, access control, side channel, password hash, encryption, digital signature, certificate, secret, coordinated disclosure. Short explanations are in the glossary (chapter @glossary).

### What comes next

Your program now withstands the strangers you have thought of. For a small core, such as a check of permissions, one would like to know more: that it is right for *every* input. Chapter @machine-proofs lets a tool prove it, and shows what such a proof is worth when an AI has written it.

## Sources {-}

1. OWASP Top 10:2025, "A01:2025 Broken Access Control", <https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/>, read in the source text at <https://github.com/OWASP/Top10>
2. Adam Shostack: "Shostack's Four Question Frame for Threat Modeling", <https://github.com/adamshostack/4QuestionFrame>
3. Go, package `os`, type `Root`, <https://pkg.go.dev/os#Root>
4. OWASP Cheat Sheet Series, "Password Storage", <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>
5. NIST Special Publication 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management", section "Password Verifiers", <https://pages.nist.gov/800-63-4/sp800-63b.html>
6. Daniel Miessler and others: SecLists, file `100k-most-used-passwords-NCSC.txt`, MIT License, <https://github.com/danielmiessler/SecLists>
7. Have I Been Pwned, API documentation, section "Pwned Passwords", <https://haveibeenpwned.com/API/V3>
8. Python Cryptographic Authority, cryptography, "Fernet (symmetric encryption)", <https://cryptography.io/en/latest/fernet/>
9. Philip Zimmermann: "Why I Wrote PGP", 1991, updated 1999, <https://www.mit.edu/~prz/EN/essays/WhyIWrotePGP.html>
10. Philip Zimmermann: "Background", <https://www.mit.edu/~prz/EN/background/background.html>
11. OWASP Cheat Sheet Series, "Cryptographic Storage", <https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html>
12. RFC 8032, "Edwards-Curve Digital Signature Algorithm (EdDSA)", January 2017, <https://www.rfc-editor.org/rfc/rfc8032>
13. Ronald L. Rivest, Adi Shamir, Leonard Adleman: "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", received in 1977, Communications of the ACM, February 1978, <https://people.csail.mit.edu/vinodv/COURSES/MAT302-S13/RSApaper.pdf>
14. systemd, "System and Service Credentials", <https://systemd.io/CREDENTIALS/>
15. RFC 9116, "A File Format to Aid in Security Vulnerability Disclosure", April 2022, <https://www.rfc-editor.org/rfc/rfc9116>
16. OWASP Cheat Sheet Series, "Vulnerability Disclosure", <https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html>
17. Eugene H. Spafford: "The Internet Worm Incident", Purdue University, Technical Report CSD-TR-933, <https://www.cerias.purdue.edu/techreports-ssl/public/933.pdf>
18. United States General Accounting Office: "Computer Security: Virus Highlights Need for Improved Internet Management", June 1989, <https://www.gao.gov/assets/imtec-89-57.pdf>

Juna, Tilda, Birk and the party are invented.
