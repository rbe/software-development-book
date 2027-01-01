# Login and its attacks

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can explain what a login proves and what a session is, send a login through another service and check its proof, and show with your own Aimee that four common attacks fail.
- **Prerequisites:** chapters @networking, for TLS and certificates, @data-structures, for the cryptographic hash, and @web-application, with your state from there. You need Go, `make`, `curl` and a browser.
- **Why it matters:** Alone: the first second user turns a program for yourself into one with a door. With AI: a login that lets everybody in looks like one that works, so attack your own.
- **Languages:** Go leads. Python and Rust do not appear.
- **Aimee:** before: pages without login, for this computer only. After: a login with password or through another service, sessions, a limit on attempts, a Content Security Policy, and guards in front of the JSON interface too. `aimeed user NAME` makes a user. A third migration adds `users`, `tokens` and `identities`. Everybody who is logged in sees all notes. All later chapters start from this state.
- **People:** Lou Montulli.
- **Security Book:** `untrusted-input`: XSS, CSRF and cookies, in the section on foreign code. `one-password`: passkeys, in the section on another service. `web-proxy`: limits per address and a login in front, in the section on limits.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS, the pages in Chromium. No other browser, no real provider. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
In the booking page of a rowing club, everybody chooses their name from a list. The four-seater is booked for months in the name of the treasurer, who cannot swim. The summary returns to the treasurer. The scene is invented, and Kofi of the club returns in the story about the town hall.

## Outline and content
- A boat for somebody who cannot swim: who is there?
  - Aimee gets a door
  The scene. Commit, branch, copy, `git diff --stat`, the table "What changed". `members` in front of pages and interface.
- Login, sessions and cookies
  - The password
  - The session
  Authentication and authorization, Argon2id with salt, a random ticket in a cookie, its settings.
- Login through another service: OAuth 2.0 and OpenID Connect
  - The way as a whole
  - Two standards, one on top of the other
  - The way there and back
  - Three secrets for the way
  - Check the proof
  - Known is not allowed
  First the way as a story in six steps, then the words of the standard, then the real requests of `trials/practice.go`. What each check stops, what the provider learns and vouches for.
- Limit the attempts to log in
  Why locking an account and counting addresses fail, device cookies, waiting that doubles.
- XSS and CSRF: foreign code in your page
  - XSS: a note that is a program
  - CSRF: a foreign page with your cookie
  `trials/stranger.go`, escaping, Content Security Policy, `Sec-Fetch-Site`.
- Exercise: be your own stranger
  See below.

## Figures
- `login-flow.svg`: the seven steps of a login through another service. Caption: "The browser carries only a code. The proof goes straight from server to server. Step 7 is Aimee's own: it begins a session."

## Exercise
- Part A: a note with a script, with and without escaping (15 minutes)
- Part B: past the browser with `curl` (15 minutes)
- Part C: guess passwords as a stranger and as the owner (15 minutes)
- Part D: remove the check against foreign sites (20 minutes)
- Part E: a button "Log out everywhere", alone (45 minutes)

## Take care
- The JSON interface needs the same guard as the pages.
- The reader must delete `web/note_test.go` of @web-application, or `go test ./web` finds two functions `start`.
- Cookies do not know ports. The provider runs on `localhost` and Aimee on `127.0.0.1`, so that the provider does not get Aimee's cookies.
- With `SameSite=Strict`, the session would be missing after the way back from the provider. `Lax` is right here.
- `form-action` in the Content Security Policy must name the provider, because the button is a form.
- Starting the login through another service is a `POST`. As a link, a foreign page could connect an account of its own with yours.
- Count an attempt before the password is checked, never after it.
- An access token proves no login. Check `aud`.
- `trials/stranger.go` is faulty on purpose, and `trials/provider` asks for no password.
- The glossary entry for the password hash belongs to the chapter on security.

## New terms
authentication (Authentifizierung), authorization (Autorisierung), session (Sitzung), cookie, OAuth 2.0, OpenID Connect, rate limiting (Anfragebegrenzung), cross-site scripting, cross-site request forgery

## Sources
- OWASP Cheat Sheet Series, "Password Storage Cheat Sheet", <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>
- NIST Special Publication 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management", section "Passwords", <https://pages.nist.gov/800-63-4/sp800-63b/authenticators>
- MDN Web Docs, "Set-Cookie header", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie>
- SecurityWeek: "Web Tracking Cookies Meant to Protect Privacy: Inventor", <https://www.securityweek.com/web-tracking-cookies-meant-protect-privacy-inventor/>
- Dick Hardt (editor): RFC 6749, "The OAuth 2.0 Authorization Framework", October 2012, <https://www.rfc-editor.org/rfc/rfc6749>
- OpenID Foundation, "OpenID Connect Core 1.0", <https://openid.net/specs/openid-connect-core-1_0.html>
- RFC 9700, "Best Current Practice for OAuth 2.0 Security", January 2025, <https://www.rfc-editor.org/rfc/rfc9700.html>
- OWASP, Anton Dedov: "Slow Down Online Guessing Attacks with Device Cookies", <https://community.owasp.org/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies>
- Go, package net/http, type `CrossOriginProtection`, <https://pkg.go.dev/net/http#CrossOriginProtection>
