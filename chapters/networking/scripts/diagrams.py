"""Draws the diagrams of this chapter. Run with: make diagrams"""
from svg import Drawing

pic = Drawing(760, 330, "The way of a request and its answer",
              "The client asks DNS for the address of a name, opens a TCP connection to address and port, agrees on keys with TLS, "
              "and sends the HTTP request to the service, which asks its index and answers on the same connection. "
              "Below each station stands what you see when it fails.")
stations = [("Client", "ask.py, curl", "blue"), ("Name", "DNS", "yellow"), ("Connection", "TCP, port", "yellow"),
            ("Protection", "TLS", "yellow"), ("Service", "HTTP", "green")]
fails = [None, ["Could not", "resolve host"], ["No connection,", "or silence"],
         ["certificate", "has expired"], ["status 400, 500,", "or half an answer"]]
for i, ((name, detail, color), lines) in enumerate(zip(stations, fails)):
    x = 10 + i * 150
    pic.box(x, 70, 130, 70, [name, detail], color)
    if i:
        pic.line((x - 20, 95), (x - 2, 95))
        pic.box(x, 220, 130, 66, lines, "red", bold=0, size=14)
        pic.line((x + 65, 142), (x + 65, 218), color="red", dashed=True)
pic.text(380, 34, "request: each station needs the one before it", size=14, italic=True)
pic.line((675, 142), (675, 176), (75, 176), (75, 142))
pic.raw('<rect x="270" y="166" width="220" height="20" fill="#ffffff"/>')
pic.text(380, 181, "answer, on the same connection", size=14, italic=True)
pic.text(75, 248, "If it fails,", size=14, italic=True)
pic.text(75, 268, "you see:", size=14, italic=True)
pic.save("request.svg")

pic = Drawing(760, 430, "The beginning of a TLS connection",
              "The client sends its half of a key exchange and the name it wants. The server sends its half, and from then on everything is encrypted: "
              "the certificate, a signature over the conversation so far, then the request and the answer. "
              "Before the request, the client checks the certificate and the signature.")
pic.box(20, 14, 190, 46, ["Client"], "blue")
pic.box(550, 14, 190, 46, ["Server"], "green")
pic.line((115, 60), (115, 416), arrow=False, dashed=True)
pic.line((645, 60), (645, 416), arrow=False, dashed=True)
pic.line((115, 100), (643, 100))
pic.text(380, 91, "a new half of a key, and the name: localhost", size=14)
pic.line((645, 142), (117, 142))
pic.text(380, 133, "the other half of the key", size=14)
pic.raw('<rect x="125" y="160" width="510" height="256" rx="7" fill="#e3f1e5"/>')
pic.text(380, 182, "from here on, everything is encrypted", size=14, italic=True, color="green")
pic.line((645, 218), (117, 218))
pic.text(380, 209, "certificate: this public key belongs to localhost", size=14)
pic.line((645, 256), (117, 256))
pic.text(380, 247, "signature with the private key over all of the above", size=14)
pic.box(150, 272, 330, 42, ["Client checks both, or ends the connection"], "yellow", bold=0, size=14)
pic.line((115, 352), (643, 352))
pic.text(380, 343, "GET /search?q=beer", size=14)
pic.line((645, 394), (117, 394))
pic.text(380, 385, "200 OK, and the hits", size=14)
pic.save("tls.svg")
