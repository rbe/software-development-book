# Security: programs that withstand attacks

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can draw up a threat model for your own program and show a test for every threat, and choose between hash, encryption and signature with reasons.
- **Prerequisites:** chapters @login and @other-peoples-code. Start with your state from chapter @other-peoples-code. You need Go, `make`, `curl` and `sqlite3`, and Python and Rust for [the sections on cryptography](#encryption-keep-it-unreadable).
- **Why it matters:** Alone: no security team looks it over again, and the hole does not show, because you are always logged in as yourself. With AI: generated code looks finished and can still have a hole.
- **Languages:** Go leads, because the holes are in Aimee. Python encrypts a backup with the library `cryptography`, Rust signs a file with `ed25519-dalek`.
- **Aimee:** before: the state of chapter @other-peoples-code, in which every user sees, deletes and brings back all notes. After: every note has an owner, and every method of `core.Notes` and `core.Aimee` takes `core.Owner` first. The folder of notes belongs to one user (`AIMEE_OWNER`). A link does not lead out of the folder. The database is private to its account. Known passwords are refused. Secrets come from files (`..._FILE`, package `secret`). A deleted note is forgotten at the logout. New: `docs/threats.md`, `SECURITY.md`, decision record 5. `aimee-sync` has no owners, because its folder belongs to one person.
- **People:** Phil Zimmermann, Ron Rivest, Adi Shamir and Leonard Adleman, Robert Tappan Morris.
- **Security Book:** `permission`: test only your own programs, in the first section; `risks`: weigh harm and likelihood, in the threat model; `owasp`: A01, in access control; `cryptography` and `keys-and-certificates`: for depth, after the table hash, encryption or signature; `own-scripts`: where secrets go, in the section on secrets.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. Not tried out: the lines for systemd, Have I Been Pwned, part D. On 1 January 2027, the tests also passed on macOS and Windows, on Windows without the look into the environment of a process.

## Opening scene
Juna plans a surprise party for Tilda in the Aimee that both use. Tilda searches for their own name. The reader plays both, reads and deletes the note as Tilda. The summary returns to the party.

## Outline and content
- Somebody else's note: a first hole
  The attack with harmless requests on the old state. OWASP A01. Only on your own program.
- Threat model: four questions to your program
  Shostack's questions, a sentence with who, weakness, target and harm, and a test for every threat.
- Trust boundaries
  The figure. The forgotten arrow is the folder.
  - A link that leads out
    Branch, copy, `git diff --stat`, a table "What changed".
- Access control: who may do what
  The owner as a value that the compiler demands, and in the condition of the database query.
  - Whose folder is it?
  - The attempt again
  - What the numbers give away
- Storing passwords
  Why a hash and not encryption, what salt and cost do, a list of known passwords.
- Encryption: keep it unreadable
  A copy of the database can be read, an encrypted one cannot. Authenticated encryption.
  - Where does the key live?
- Digital signatures and certificates: who sent this?
  Checksum, common secret and signature compared, with a stranger who signs too.
  - Certificates: whose key is this?
  - Hash, encryption or signature?
- Keeping secrets out of the code
  Environment, file, systemd. After a leak, first a new secret. How long private things stay in memory.
- Reporting and fixing holes
  `SECURITY.md`, `security.txt`, coordinated disclosure, six steps.
- Exercise: a door too many

## Figures
- `trust.svg`: the senders of foreign data, the check for each, and the core behind them. Caption: "The checks stand on the line, because there the data is still in one place. Behind it, everybody relies on them."

## Exercise
- Part A: install it and attack (20 minutes)
- Part B: close it (25 minutes)
- Part C: one byte (15 minutes)
- Part D: your own program (30 minutes)

## Take care
- The look back at all of part II stands at the end of @history, not here.
- Only harmless input, and only against the reader's own Aimee.
- The practice database must have Juna as user 1, because `/export?owner=1` depends on it.
- Tilda's cookie survives the change of the code, but not the change of the password.
- `parts/export` is faulty on purpose and not installed.
- The full list of passwords contains what looks like names of real people. `login/known.txt` holds only patterns and phrases.
- `correct horse battery staple` is not on our list, and the text says that it is bad outside of a book.
- The line number in the output of `TestContract` changes with `storetest.go`.
- Numbers from the benchmark: 21.6 ms for each guess, so 6 hours for a million and 36 minutes for 100,000.

## New terms
threat model (Bedrohungsmodell), trust boundary (Vertrauensgrenze), access control (Zugriffskontrolle), side channel (Seitenkanal), password hash (Passwort-Hash), encryption (Verschlüsselung), digital signature (Digitale Signatur), certificate (Zertifikat), secret (Geheimnis), coordinated disclosure (Koordinierte Offenlegung)

## Sources
- OWASP Top 10:2025, "A01:2025 Broken Access Control", <https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/>, read in the source text at <https://github.com/OWASP/Top10>
- Adam Shostack: "Shostack's Four Question Frame for Threat Modeling", <https://github.com/adamshostack/4QuestionFrame>
- Go, package `os`, type `Root`, <https://pkg.go.dev/os#Root>
- OWASP Cheat Sheet Series, "Password Storage", <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>
- NIST Special Publication 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management", section "Password Verifiers", <https://pages.nist.gov/800-63-4/sp800-63b.html>
- Daniel Miessler and others: SecLists, file `100k-most-used-passwords-NCSC.txt`, MIT License, <https://github.com/danielmiessler/SecLists>
- Have I Been Pwned, API documentation, section "Pwned Passwords", <https://haveibeenpwned.com/API/V3>
- Python Cryptographic Authority, cryptography, "Fernet (symmetric encryption)", <https://cryptography.io/en/latest/fernet/>
- Philip Zimmermann: "Why I Wrote PGP", 1991, updated 1999, <https://www.mit.edu/~prz/EN/essays/WhyIWrotePGP.html>
- Philip Zimmermann: "Background", <https://www.mit.edu/~prz/EN/background/background.html>
- OWASP Cheat Sheet Series, "Cryptographic Storage", <https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html>
- RFC 8032, "Edwards-Curve Digital Signature Algorithm (EdDSA)", January 2017, <https://www.rfc-editor.org/rfc/rfc8032>
- Ronald L. Rivest, Adi Shamir, Leonard Adleman: "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", received in 1977, Communications of the ACM, February 1978, <https://people.csail.mit.edu/vinodv/COURSES/MAT302-S13/RSApaper.pdf>
- systemd, "System and Service Credentials", <https://systemd.io/CREDENTIALS/>
- RFC 9116, "A File Format to Aid in Security Vulnerability Disclosure", April 2022, <https://www.rfc-editor.org/rfc/rfc9116>
- OWASP Cheat Sheet Series, "Vulnerability Disclosure", <https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html>
- Eugene H. Spafford: "The Internet Worm Incident", Purdue University, Technical Report CSD-TR-933, <https://www.cerias.purdue.edu/techreports-ssl/public/933.pdf>
- United States General Accounting Office: "Computer Security: Virus Highlights Need for Improved Internet Management", June 1989, <https://www.gao.gov/assets/imtec-89-57.pdf>
