# Networking: programs talk to each other

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can make a web request by hand, explain every line of the answer and change an interface without breaking others.
- **Prerequisites:** chapter @concurrency, with `aimeed` and its index, and chapter @operating-system. You need Go, Python, Rust with Cargo, `curl`, and for TLS also OpenSSL 3.
- **Why it matters:** Alone: when something fails, you find out yourself which station is to blame. With AI: AI services are services on a network too, and generated code likes to assume that they always answer.
- **Languages:** Go leads and answers. Python asks, Rust reads the same answer, a small Go client shows the silent zero value.
- **Aimee:** before: `aimeed` answers queries from standard input. After: `aimeed` answers on `127.0.0.1:8080` with `GET /search`, `GET /notes/{name}` and `POST /notes`. Package `api` is the HTTP part and knows only the interface `api.Notes`; package `folder` implements it with files and the index. Setting `AIMEE_PORT`. The reader writes `query.Wanted` first, with `query/wanted_test.go` as the check, and then copies the rest on a branch. The copy leaves out the folder `query`, so the reader's own parser stays.
- **People:** Vint Cerf and Robert Kahn.
- **Security Book:** `network-and-command-line`: layers, addresses and ports, in the section on addresses; `traffic-analysis`: what an eavesdropper sees, in the section on TLS.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS. On 1 January 2027, the tests also passed on macOS and Windows, on Windows without the certificates of our own.

## Opening scene
The heating app says "Something went wrong", because the certificate of the manufacturer expired at midnight. The section on TLS and the summary return to it.

## Outline and content
- A question goes on a journey: client and server
  - Give Aimee a door
  The scene. Client and server as roles. The figure with the stations. Aimee gets a door, first question with `curl`.
- Addresses, ports and names (DNS)
  Parts of an address, IPv4 and IPv6 (`127.0.0.1`, `::1`), loopback, port in use, why there is no setting for the address, DNS and its memory. Two stations, two messages. Link to the Security Book.
- TCP in brief
  Unreliable packets, reliable stream. The ten packets of one question. A stream has no borders. UDP in two sentences, and HTTP/3, which runs over QUIC and so over UDP.
- HTTP by hand
  - The status says whose turn it is
  - The server side
  - The server forgets you
  Tim Berners-Lee and the one-line HTTP of 1991. A request with `printf` and `nc`, every line explained. Status by first digit. The server in Go, the interface `Notes`. Statelessness.
- TLS: who is listening?
  - Encryption: one key for both, and how to agree on it
  - Signature and certificate: the right one at the other end
  - Try all three failures
  - The option that switches it all off
  What an eavesdropper reads. Explained in full, because Ralf wants it: one key for both, Diffie-Hellman with small numbers, signature, certificate, authority, chain, renewal, what a certificate does not prove. Unknown authority, wrong name, expired, each with a trial. What stays visible. Never switch the check off. Link to the Security Book.
- JSON and other formats
  Serialization. Go writes, Python and Rust read. What gets lost. Other formats in a few sentences.
- Design an API: REST
  - Trust no request
  API, resources and methods, promises of the methods, `POST /notes` with `curl`. Limits, no path from outside, exclusive create, only `application/json`.
- Change an API without breaking others
  An added and a renamed field with three old clients. Table of changes, renaming in three steps, versions.
- Timeouts and errors: when nobody answers
  A silent server. Limits on both sides. One message for each station.
- Exercise: hang up in the middle of an answer
  See below.

## Figures
- `request.svg`: the stations of a request and the message of each when it fails. Caption: "Each station needs the one before it. So the message tells you how far the request came."
- `tls.svg`: the beginning of a TLS connection. Caption: "Two messages are enough for a common secret. The request is sent only after the client knows with whom it shares that secret."

## Exercise
- Part A: record three conversations and explain every line (15 minutes)
- Part B: a client that says nothing (5 minutes)
- Part C: stop the service in the middle of the answer (15 minutes)
- Part D: add a field without breaking the old clients, alone (30 minutes)

## Take care
- The address is fixed to the loopback, because there is no login yet. @login changes that.
- encryption, digital signature and certificate are explained here, but their glossary entries belong to @secure-programs.
- Python checks authorities strictly: without `keyUsage`, it refuses the practice authority that `curl` accepts.
- The dates of Let's Encrypt age. Check them before a release.
- Under `fence.conf`, `POST /notes` needs `ReadWritePaths` and the right of the group to write.

## New terms
client, server, protocol (Protokoll), IP address (IP-Adresse), port, DNS, TCP, UDP, HTTP, statelessness (Zustandslosigkeit), TLS, serialization (Serialisierung), JSON, API (Programmierschnittstelle), REST, backward compatibility (Abwärtskompatibilität), API versioning (API-Versionierung), timeout (Zeitgrenze)

## Sources
- Paul Mockapetris: RFC 1034, "Domain names - concepts and facilities", 1987, <https://www.rfc-editor.org/rfc/rfc1034>
- RFC 9293, "Transmission Control Protocol (TCP)", 2022, <https://www.rfc-editor.org/rfc/rfc9293>
- Barry M. Leiner, Vinton G. Cerf, Robert E. Kahn and others: "A Brief History of the Internet", Internet Society, <https://www.internetsociety.org/internet/history-internet/brief-history-internet/>
- Jon Postel: RFC 768, "User Datagram Protocol", 1980, <https://datatracker.ietf.org/doc/html/rfc768>
- Mike Bishop (editor): RFC 9114, "HTTP/3", 2022, <https://www.rfc-editor.org/rfc/inline-errata/rfc9114.html>
- CERN, "A short history of the Web", <https://home.cern/science/computing/the-birth-of-the-web/short-history-web/>
- Tim Berners-Lee: "The Original HTTP as defined in 1991", <https://www.w3.org/hypertext/WWW/Protocols/HTTP/AsImplemented.html>
- RFC 9110, "HTTP Semantics", 2022, section 3.3, <https://www.rfc-editor.org/rfc/rfc9110.html>
- Eric Rescorla: RFC 9846, "The Transport Layer Security (TLS) Protocol Version 1.3", July 2026, <https://www.rfc-editor.org/rfc/rfc9846.html>
- Whitfield Diffie, Martin E. Hellman: "New Directions in Cryptography", IEEE Transactions on Information Theory, volume 22, number 6, November 1976, <https://ee.stanford.edu/~hellman/publications/24.pdf>
- Let's Encrypt, "How It Works", <https://letsencrypt.org/how-it-works/>
- Let's Encrypt, "From 90 to 45", 2 December 2025, <https://letsencrypt.org/2025/12/02/from-90-to-45>
- Tim Bray (editor): RFC 8259, "The JavaScript Object Notation (JSON) Data Interchange Format", 2017, <https://www.rfc-editor.org/rfc/rfc8259>
- Roy Thomas Fielding: "Architectural Styles and the Design of Network-based Software Architectures", dissertation, University of California, Irvine, 2000, chapter 5, <https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style>
- MDN Web Docs, "HTTP request methods", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods>
- Go, package net/http, type `Server`, <https://pkg.go.dev/net/http#Server>
