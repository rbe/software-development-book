# A web application from front to back

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can build a small web application and say for every line whether it runs in the browser or on the server.
- **Prerequisites:** chapter @networking, for HTTP, status and TLS, and your state from chapter @databases. You need Go, `make`, `curl` and a browser.
- **Why it matters:** Alone: one person can build both halves today, if they know which half a line belongs to. With AI: a page is generated in a minute and looks the same whether the server checks anything or not.
- **Languages:** Go leads on the server, JavaScript runs in the browser, with HTML and CSS as an overview. Python and Rust do not appear.
- **Aimee:** before: `aimeed` answers everybody on this computer with JSON. After: package `web` with pages, a login with password or through another service, sessions, a limit on attempts, and guards in front of the JSON interface too. `aimeed user NAME` makes a user. Everybody who is logged in sees all notes.
- **People:** Håkon Wium Lie and Bert Bos, Brendan Eich, Lou Montulli.
- **Security Book:** `untrusted-input`: XSS, CSRF and cookies, in the section on foreign code. `one-password`: passkeys, in the section on another service. `web-proxy`: limits per address and a login in front, in the section on limits.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS, the pages in Chromium. No screen reader, no other browser, no real provider, no macOS, no Windows.

## Opening scene
A page for booking the laundry room allows two slots a week, but only a script in the browser checks it. An old tablet does not run the script, and one apartment gets the whole Saturday. The summary returns to the tablet.

## Outline and content
- Two programs, one page: browser and server
  - Aimee gets a face
  The scene, frontend and backend, the figure, the first start with a user.
- HTML: the content
  Elements, attributes, a form as a request, the DOM.
- CSS: the look
  Rules, `rem`, the cascade. Hidden is not secret.
- JavaScript: the behavior
  `search.js` asks the JSON interface and changes the DOM. The page works without it.
- The server: routes, templates, answers
  `members` in front of pages and interface, templates, a table that says what runs where.
- Forms, and why you never trust them
  Checks in the browser are comfort, those on the server are the rule. 303 after a `POST`.
- Login, sessions and cookies
  - The password
  - The session
  Authentication and authorization, Argon2id with salt, a random ticket in a cookie, its settings.
- Login through another service: OAuth 2.0 and OpenID Connect
  - The way there and back
  - Three secrets for the way
  - Check the proof
  - Known is not allowed
  Access without a password, the ID token on top. The real requests of `trials/practice.go`. What each check stops, what the provider learns and vouches for.
- Limit the attempts to log in
  Why locking an account and counting addresses fail, device cookies, waiting that doubles.
- XSS and CSRF: foreign code in your page
  - XSS: a note that is a program
  - CSRF: a foreign page with your cookie
  - The address of the house
  `trials/stranger.go`, escaping, Content Security Policy, `Sec-Fetch-Site`, and the `Host` header that chapter @networking left open.
- Accessibility: usable without a mouse
  The three most common faults, the test with the keyboard, the frame, `role="status"`.
- Exercise: be your own stranger
  See below.

## Figures
- `browser-and-server.svg`: which part runs where, and what travels between them. Caption: "All files lie on the server. What matters is where they run. Everything on the red arrow is only a claim."
- `login-flow.svg`: the seven steps of a login through another service. Caption: "The browser carries only a code. The proof goes straight from server to server."
- `search-page.png`: a real picture of the search page in Chromium. Caption: "The query language works on the page too. The thick frame shows where the keyboard is."

## Exercise
- Part A: a note with a script, with and without escaping (15 minutes)
- Part B: past the browser with `curl` (15 minutes)
- Part C: guess passwords as a stranger and as the owner (15 minutes)
- Part D: remove the check against foreign sites (20 minutes)
- Part E: a button "Log out everywhere", alone (45 minutes)

## Take care
- The JSON interface needs the same guard as the pages.
- Cookies do not know ports. The provider runs on `localhost` and Aimee on `127.0.0.1`, so that the provider does not get Aimee's cookies.
- With `SameSite=Strict`, the session would be missing after the way back from the provider. `Lax` is right here.
- `form-action` in the Content Security Policy must name the provider, because the button is a form.
- Starting the login through another service is a `POST`. As a link, a foreign page could connect an account of its own with yours.
- Count an attempt before the password is checked, never after it.
- An access token proves no login. Check `aud`.
- `trials/stranger.go` is faulty on purpose, and `trials/provider` asks for no password.
- The glossary entry for the password hash belongs to the chapter on security.

## New terms
frontend, backend, HTML, CSS, JavaScript, DOM, session (Sitzung), cookie, authentication (Authentifizierung), authorization (Autorisierung), OAuth 2.0, OpenID Connect, rate limiting (Anfragebegrenzung), cross-site scripting, cross-site request forgery, accessibility (Barrierefreiheit)

## Sources
- MDN Web Docs, "Introduction to the DOM", <https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Introduction>
- W3C: "A brief history of CSS until 2016", <https://www.w3.org/Style/CSS20/history.html>
- Allen Wirfs-Brock, Brendan Eich: "JavaScript: The First 20 Years", 2020, <https://zenodo.org/record/4960086>
- Go, package html/template, <https://pkg.go.dev/html/template>
- OWASP Cheat Sheet Series, "Password Storage Cheat Sheet", <https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html>
- NIST Special Publication 800-63B-4, "Digital Identity Guidelines: Authentication and Authenticator Management", section "Passwords", <https://pages.nist.gov/800-63-4/sp800-63b/authenticators>
- MDN Web Docs, "Set-Cookie header", <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie>
- SecurityWeek: "Web Tracking Cookies Meant to Protect Privacy: Inventor", <https://www.securityweek.com/web-tracking-cookies-meant-protect-privacy-inventor/>
- Dick Hardt (editor): RFC 6749, "The OAuth 2.0 Authorization Framework", October 2012, <https://www.rfc-editor.org/rfc/rfc6749>
- OpenID Foundation, "OpenID Connect Core 1.0", <https://openid.net/specs/openid-connect-core-1_0.html>
- RFC 9700, "Best Current Practice for OAuth 2.0 Security", January 2025, <https://www.rfc-editor.org/rfc/rfc9700.html>
- OWASP, Anton Dedov: "Slow Down Online Guessing Attacks with Device Cookies", <https://community.owasp.org/Slow_Down_Online_Guessing_Attacks_with_Device_Cookies>
- Go, package net/http, type `CrossOriginProtection`, <https://pkg.go.dev/net/http#CrossOriginProtection>
- W3C, "Web Content Accessibility Guidelines (WCAG) 2.2", <https://www.w3.org/TR/WCAG22/>
- WebAIM, "The WebAIM Million", report of 2026, <https://webaim.org/projects/million/>
