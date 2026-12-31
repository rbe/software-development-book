"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 520, "Login through another service",
              "Aimee sends the browser to the provider with state, nonce and code_challenge. The provider asks the person and sends the browser "
              "back with a code and the state. Then Aimee exchanges the code, its secret and the code_verifier directly with the provider for an "
              "ID token, checks signature, issuer, audience, expiry and nonce, and begins a session of its own.")
for x, name, color in ((90, "Aimee", "green"), (380, "Browser", "blue"), (670, "Provider", "yellow")):
    pic.box(x - 80, 14, 160, 42, [name], color)
    pic.line((x, 56), (x, 508), arrow=False, dashed=True)


def step(number, start, end, y, *lines):
    pic.line((start, y), (end - 2 if end > start else end + 2, y))
    for i, words in enumerate(reversed(lines)):
        pic.text((start + end) / 2, y - 9 - i * 17, (f"{number}. " if i == len(lines) - 1 else "") + words, size=14)


step(1, 90, 380, 112, "go there, with state,", "nonce, code_challenge")
step(2, 380, 670, 144, "GET /authorize?...")
pic.box(480, 154, 190, 46, ["asks for the password,", "which Aimee never sees"], "yellow", bold=0, size=14)
step(3, 670, 380, 250, "go back, with a code", "and the state")
step(4, 380, 90, 281, "GET /login/back?...")
pic.raw('<rect x="100" y="296" width="560" height="104" rx="7" fill="#e3f1e5"/>')
pic.text(380, 316, "without the browser, from server to server", size=14, italic=True, color="green")
step(5, 90, 670, 350, "POST /token: code, client secret, code_verifier")
step(6, 670, 90, 386, "ID token, signed: iss, sub, aud, exp, nonce")
pic.box(20, 412, 300, 44, ["checks the token, looks up iss and sub"], "green", bold=0, size=14)
step(7, 90, 380, 492, "Set-Cookie: session=...")
pic.save("login-flow.svg")
