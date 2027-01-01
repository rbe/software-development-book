# Understanding the cloud

**Learning goal:** After this chapter you can choose fitting cloud services for a project and estimate the monthly cost beforehand.

**Prerequisites:** chapters @containers and @networking. Start with your state from chapter @containers. An account with a provider is not needed: everything can be rehearsed on your own computer.

> **Tested with:** Every program, command and output was run on Ubuntu 26.04 LTS with Podman 5.7.0, podman-compose 1.5.0, OpenSSH 10.2, Caddy 2.11.9, Pebble 2.10.3 and PostgreSQL 18, on 29 December 2026. The rented server was a container on the same computer, set up by the files in `rehearsal/`. The tunnels in [the section on reaching Aimee at home](#reach-it-without-making-it-public) were run on 31 December 2026 without containers: with OpenSSH 10.2 and WireGuard (`wireguard-go`) between three separate networks on one computer, which played the home, the server and the road. We rented nothing. So these things were not tried out: a real router at home, a real telephone, a real bill, a provider's console and firewall, a region, real DNS, a certificate from a public authority, and the restart of a server. On 1 January 2027, the tests of this chapter also passed on Windows, in Ubuntu under WSL. macOS was not tried out. All prices are invented. Laws and other people's documentation: state of December 2026.

## Somebody else's computer: what the cloud is

Fenna keeps bees. The hives stand in seven places, the farthest one 40 kilometers from home, and since spring Aimee knows about all of them: which queen is marked blue, which hive needs a new floor. On Saturday, Fenna stands in front of hive 7 with sticky gloves and wants to know when it was last treated against mites. The answer is in Aimee. Aimee is on the laptop, the laptop is in the kitchen, and its lid is closed.

The program works. It is only in the wrong place. It needs a computer that never sleeps, that has a public address, and that somebody looks after when a disk dies.

You can rent such a computer. That is the core of the **cloud**: somebody else's computers, rented through a web page or a program, in minutes and by the hour. The US standards institute NIST wrote down in 2011 what makes the difference to ordinary renting [1]. You help yourself, without a phone call. The service is reached over the network. Many customers share the machines. You can get more or less of it quickly. And what you use is measured, which is a polite way of saying: billed.

The night shift of a whole team comes along with the computer, and so does its bill. And a setup is quickly written: an assistant delivers a complete one in a minute, and it looks finished. That a database in it is open to the world, or costs many times what you need, is not an error message anywhere. You notice it on the bill, or in the newspaper.

What will be in public at the end of this chapter? A small Aimee. It has the pages, the login, the search for words, and the invented collection. It has no models, so it does not find by meaning, and it answers no questions in sentences. The models would need a much larger server, and Fenna's own notes have no business on a server for practice. How Fenna gets at them all the same, at hive 7, is a section of its own: [reach it without making it public](#reach-it-without-making-it-public).

Many companies rent out such computers. This book names no favorite, and the steps work with any of them. The names differ, though, so here is a small dictionary. The words on the right are what you look for in your provider's web interface, the *console*:

| What you need | Look for |
|---|---|
| a Linux computer with a public address | server, virtual machine, VPS, instance, compute |
| your key for the first login | SSH keys |
| a filter in front of the server | firewall, security group, network rules |
| the disk, and copies of it | volume, block storage; snapshot, backup |
| space for files, reached over HTTP | object storage, bucket |
| running an image without a server | container service, app platform |
| running a function without a server | functions, serverless |
| who may do what | IAM, members, roles, API tokens |
| what it costs | billing, cost, budget, alerts |

## Servers, managed services, serverless

You can rent at different heights. The higher you go, the more work the provider does, and the less you can decide.

![A table with four columns and five layers. On your own computer, you look after everything. On a rented server, the provider has the machine, power and building, and everything from the operating system up is yours. With a managed service, only accounts and data are left to you. With a function, your program and your data are yours, and the rest belongs to the provider. The last line says what you pay for.](../images/who-does-what.svg)
*Figure: The upper line is blue everywhere. No provider takes your accounts and your data off your hands.*

**Infrastructure as a service** is the second column: you rent servers, disks and networks and look after the rest yourself, from the operating system up. A **managed service** is a finished program that the provider runs for you: a database, a mail server, a registry for images. The provider installs the updates and replaces broken disks. What you store in it, and who gets in, stays your affair. The chapter ["The Office in the Cloud"](https://github.com/rbe/security-book/blob/main/chapters/office-cloud/content/office-cloud.md) of the Security Book shows with a forgotten link what happens when nobody feels responsible for that part.

**Serverless** is the last column. There are servers, of course. You just never see one. You hand over a function or an image, and the provider starts it when a request arrives, starts more of them when many arrive, and charges for the time in which they run [2]. If nobody comes, nothing runs, and often nothing is charged.

### A function without a server

Which job suits that? One that is short, that is needed only now and then, and that remembers nothing. For Aimee, there is one that should even run somewhere else: looking from outside whether Aimee still answers. A watchman who sleeps in the same house notices nothing when the house burns down. In Python, it is one file:

```python {file=function/look.py}
def handle(event: dict) -> dict:
    """Says whether the login page answers, and how many days its certificate still lasts. Needs nothing from event."""
    host = urlsplit(os.environ["AIMEE_ADDRESS"]).netloc
    connection = HTTPSConnection(host, timeout=5)
    try:
        connection.connect()
        ends = ssl.cert_time_to_seconds(connection.sock.getpeercert()["notAfter"])
        connection.request("GET", "/login")
        status = connection.getresponse().status
    except OSError as error:
        return {"well": False, "problem": str(error)}
```

`event` is what the caller sends, already turned into a map. The result goes back the same way. Each service wants its functions in a form of its own, with other names and further parameters. So keep the work in a plain function like this one, and let the few lines that a provider demands call it. Notice where the address comes from: a setting, not the event. Otherwise anybody could make your function call any address.

What is different from a service that runs all the time? Predict what this function answers when it is called twice:

```python {file=parts/count.py}
calls = 0


def handle(event: dict) -> dict:
    global calls
    calls += 1
    return {"calls": calls}
```

`rehearsal/functions.py` plays the provider here. It starts a fresh process for each call, and notes the time. You will start it in [the next section](#run-aimee-in-public). Then copy `count.py` to `function/` and ask twice:

```console {os="Linux, macOS"}
$ curl -d '{}' http://127.0.0.1:9000/count
{"calls": 1}
$ curl -d '{}' http://127.0.0.1:9000/count
{"calls": 1}
```

The function has forgotten the first call. Real services often keep a process for a while and use it again, so there you may see 1, 2 and then 1 again. Rely on neither. What has to last goes into a database. The fresh start also takes time, a *cold start*. With our small function, it was less than a tenth of a second.

`aimeed` is a bad candidate for this. It watches a folder, keeps failed logins in memory and has its database in a file. It wants a computer that stays.

## Run Aimee in public

A rented server costs money from the first hour, and mistakes on it are public. So we rehearse. `rehearsal/compose.yaml` builds a small cloud on your computer from three containers: a server with nothing but SSH and Podman, an authority that signs certificates, and the service for functions. Their network plays the Internet, and in it the server is called `aimee.test`. Names that end in `.test` are reserved for such trials and lead nowhere in the real DNS [3].

Commit your work, make a branch with `git switch -c cloud`, and copy the folder `cloud` of the [examples](https://github.com/rbe/software-development-examples) over your state. Then look, as in section @copy-a-new-state-and-keep-your-own:

```console {os="Linux, macOS"}
$ git diff --stat
$ git status --short -uall
```

In our folder, 5 old files change and 23 new ones arrive. If your `Makefile` or `.gitignore` had lines of your own, put them back. `aimeed` itself has not changed at all. **What changed**, in reading order:

| File | What it does |
|---|---|
| `public.yaml`, `front/Caddyfile` | what runs on the server, and what stands in front |
| `prepare.sh` | prepares a new server, once |
| `rehearsal/` | the small cloud on your own computer |
| `cmd/aimee-bill/`, `prices/` | calculate a month before you pay for it |

Now build the image of Aimee, make a key for the server, and start the small cloud:

```console {os="Linux, macOS"}
$ podman build -t localhost/aimee .
$ ssh-keygen -t ed25519 -f ~/.ssh/aimee
$ podman compose -f rehearsal/compose.yaml build
$ sh rehearsal/begin.sh
$ cat rehearsal/ssh-config >> ~/.ssh/config
```

**Windows:** Do this chapter in Ubuntu under WSL, the Linux inside Windows. The commands are written for a Linux shell.

> **Careful:** The practice server runs containers inside a container and gets the option `privileged` for that. With Podman as a normal user, it still has no more rights than you. With Docker, it would be root on your computer. Use Podman here.

SSH is the way into a computer without a screen. Its key works like the pair of keys in chapter @networking: the private half stays with you in `~/.ssh/aimee`, and the public half, `aimee.pub`, lies on the server. At a provider, you paste the public half into the console before you order. The last command above writes an entry named `server` into your settings for SSH:

```text {file=rehearsal/ssh-config}
Host server
  HostName 127.0.0.1
  Port 2222
  User aimee
  IdentityFile ~/.ssh/aimee
```

For the real server, you exchange the address and the port in these lines. Everything from here on is the same for both.

### Prepare the server

A new server knows only `root`. We use that account once, for a script:

```console {os="Linux, macOS"}
$ ssh root@server sh < prepare.sh
ready
```

`prepare.sh` installs Podman and makes an account `aimee` that is not an administrator. It allows SSH only with a key, and lets `aimee` open the ports from 80 on, which is otherwise reserved for root. It also sees to it that Aimee's containers start again after a restart of the server. (Some providers give you an account with `sudo` in place of `root`. Then it is `ssh NAME@server sudo sh < prepare.sh`, and the key must first be in the file for `root`.)

Why so strict? Your server stands on the open Internet from its first second, without your router in front of it. The chapter ["Rented Servers in the Cloud"](https://github.com/rbe/security-book/blob/main/chapters/rented-servers/content/rented-servers.md) of the Security Book hardens one completely. Do one more thing from there: in the provider's own firewall, open port 22 only for your address, ports 80 and 443 for everybody, and nothing else.

### A program in front

`aimeed` speaks no TLS. In chapter @networking, `trials/front.go` did that in front of it, with a certificate from your own authority. For the real Internet we take Caddy, a web server written in Go. It is a *reverse proxy*: it accepts the connections from outside and passes the requests on. And it gets its certificates by itself, renews them, and sends visitors from HTTP to HTTPS [4]. All it needs to know is this:

```text {file=front/Caddyfile}
{$AIMEE_NAME} {
	reverse_proxy aimee:8080
}
```

How does the authority know that the name is yours? Caddy asks for a certificate, the authority gives it a task, and then calls the name back at port 80 or 443. If the right answer comes from there, whoever asked controls the server behind the name. The protocol for this conversation is called ACME. On the real server, Caddy asks Let's Encrypt or ZeroSSL. In the rehearsal, a file in `front/practice/` sends it to Pebble, a small test server from the makers of Let's Encrypt [5].

`public.yaml` describes both containers. This is the part for Aimee:

```yaml {file=public.yaml}
  aimee: # no ports: only front can reach it
    <<: *fence
    image: localhost/aimee
    environment:
      AIMEE_ADDRESS: https://${AIMEE_NAME}
      AIMEE_OWNER: ${AIMEE_OWNER}
      AIMEE_ASK_LIMIT: ${AIMEE_ASK_LIMIT:-50}
      TZ: ${TZ:-UTC}
```

It is the image from chapter @containers, unchanged. With an address that begins with `https`, Aimee sends its cookies only over TLS. The models are missing here on purpose: the language model needs 4 GB of memory, and that would decide the price of the server. Without `AIMEE_CHAT`, the page offers no questions, and without `AIMEE_EMBED`, the search goes by words only.

### Bring it there

The image could travel through a registry. For one server, a pipe is enough: `save` writes the image, `ssh` carries it, `load` reads it at the other end.

```console {os="Linux, macOS"}
$ podman save localhost/aimee | ssh server podman load
$ ssh server mkdir aimee
$ cp public.env.example public.env
$ scp -r front collection server:aimee/
$ scp public.yaml server:aimee/compose.yaml
$ scp public.env server:aimee/.env
```

Look at what travels: the invented collection, and nothing private. For the real server, write your own name into `public.env` as `AIMEE_NAME`, and leave out `front/practice`. The rest happens on the server. Log in with `ssh server`, go into the folder with `cd aimee`, and use the commands that you know:

```console {os=Linux}
$ podman compose run --rm aimee user fenna
$ podman compose up -d
$ podman ps --format "{{.Names}} {{.Ports}}"
aimee_front_1 0.0.0.0:80->80/tcp, 0.0.0.0:443->443/tcp, 2019/tcp, 443/udp
aimee_aimee_1 8080/tcp
```

An arrow means that a port of the server leads into the container. Aimee has none. Now be the visitor. `rehearsal/visitor` tells `curl` where `aimee.test` is and which authority to believe. For the real server, leave out `-K` and the file, or open the address in the browser. Predict the first line of each answer:

```console {os="Linux, macOS"}
$ curl -K rehearsal/visitor -I https://aimee.test/login
HTTP/2 200
...
$ curl -K rehearsal/visitor -I http://aimee.test/login
HTTP/1.1 308 Permanent Redirect
...
$ curl -K rehearsal/visitor 'https://aimee.test/search?q=mites'
{"error":"log in first"}
$ curl -d '{}' http://127.0.0.1:9000/look
{"well": true, "status": 200, "days": 89}
```

The last answer is from the function. It has seen Aimee from outside. For the counter-check, run `podman stop aimee_aimee_1` on the server and ask it again: the status is 502, because Caddy answers and finds nobody behind it. `podman start aimee_aimee_1` brings Aimee back.

On the real server, one thing comes before all this: the DNS entry, from your name to the address of the server, at the company where you have the name. And be careful with repeated attempts. Let's Encrypt gives out at most five certificates for the same name in seven days [6]. For trying out, it has a second address with much higher limits, whose certificates no browser believes. Put `acme_ca https://acme-staging-v02.api.letsencrypt.org/directory` into a file `front/practice/authority.caddy`, and remove it when everything works.

> **Remember:** On a public server, only the program in front has open ports. Prove it from outside, because from the server itself everything looks reachable.

## Reach it without making it public

The collection in public is invented. Fenna's real notes name neighbors and prices, and the models are at home as well. So turn the question around. Can one person get from the road into the kitchen, and nobody else?

The computer at home sits behind a router that lets nobody in. But it may call out, and a connection that it has opened itself carries data in both directions. At home, your Aimee runs on port 8080, as in chapter @containers. Open a second terminal there:

```console {os="Linux, macOS"}
$ ssh -N -R 8090:127.0.0.1:8080 server
```

`-R` asks the server to open its port 8090, and to pass on to your computer whatever arrives there. `-N` means that no command shall run. The line prints nothing and stays. Now predict what the server itself gets at this port:

```console {os="Linux, macOS"}
$ ssh server curl -sS http://127.0.0.1:8090/login
Aimee has another address: 127.0.0.1:8080
```

The way works, because this answer comes from your kitchen. And Aimee refuses. It compares the address in the request with its own (chapter @web-application), and `8090` is not `8080`. Do not weaken this check. Let the way end at the right address, on the laptop that is on the road:

```console {os="Linux, macOS"}
$ ssh -N -L 8080:127.0.0.1:8090 server
```

`-L` is the opposite: port 8080 of this laptop leads to port 8090 of the server, and from there home. In its browser, `http://127.0.0.1:8080` shows the login page, and `AIMEE_ADDRESS` stays as it was. A search for `hive` then found a note that existed only at home:

```text
"title":"Hive 7, treated against mites", "excerpt":"On 14 August, with formic acid. Look again in October."
```

Two lines are not enough without the counter-check. A stranger tries port 8090 from outside. (203.0.113.5 stands for the address of the server.)

```console {os="Linux, macOS"}
$ curl http://203.0.113.5:8090/login
curl: (7) Failed to connect to 203.0.113.5 port 8090 after 0 ms: Could not connect to server
```

SSH opens such a port only for the server itself, unless its administrator allows more with `GatewayPorts` [7]. A connection that travels inside another, encrypted one is called a **tunnel**. If one computer plays both home and road in your rehearsal, its port 8080 is taken, and the trial ends with the answer to the server. That proves the first half.

### A network of your own: WireGuard

On a telephone, two commands for SSH are no pleasure. There you want a **virtual private network**, VPN for short: devices in different places get a network that only they share, and everything in it travels encrypted through the Internet. WireGuard makes one with very little. Each device has a pair of keys, and a list of the public keys that it knows [8]. This is the file of the computer at home:

```text
[Interface]
PrivateKey = ...
ListenPort = 51820

[Peer]
PublicKey = ...
AllowedIPs = 10.8.0.2/32
```

`Peer` is the telephone, which has the address `10.8.0.2` in the new network. The computer at home is `10.8.0.1`, and the router passes port 51820 on to it. So Aimee needs a new address, and it should listen nowhere else:

```console {os="Linux, macOS"}
$ AIMEE_LISTEN=10.8.0.1 AIMEE_ADDRESS=http://10.8.0.1:8080 bin/aimeed
```

`http` is enough here, because the VPN encrypts. From the road, `http://10.8.0.1:8080` showed the login page. The ordinary address of the same computer refused the connection. Then we deleted the telephone's key at home, and the next attempt got no answer at all. The chapter ["Setting Up and Running a VPN"](https://github.com/rbe/security-book/blob/main/chapters/vpn/content/vpn.md) of the Security Book goes through all steps, with the programs for each system.

| | Tunnel through the server | WireGuard to your home |
|---|---|---|
| It needs | the rented server | a router that passes one port on, and a public address at home |
| Who could read along | whoever controls the server, because both tunnels end there | only the two ends |
| Strangers find | SSH, which is open anyway | nothing: a packet without a known key got no answer |
| It suits | a laptop, now and then | a telephone, every day |

Both have the same price. A computer at home has to be on, day and night, with its lid open, and it wants updates. Each device has a key that you must look after. If the telephone is lost, delete its key at home the same day. Until then, whoever finds it unlocked is Fenna, for as long as the login lasts.

## A managed database

Aimee's notes lie in an SQLite file on the disk of the server. Many guides would now tell you to rent a database. What would you get for that?

| The provider does | You still do |
|---|---|
| install, update and restart the database | the schema, the migrations, good queries |
| copies every day, often back to any minute | try out whether one can be restored |
| a second machine that takes over | reconnect when that happens |
| a disk that grows | pay for it, delete what is old |

That is a lot of night shift. The prices are accordingly, because a managed database runs around the clock, even if nobody asks it anything. There is a second price, which the bill does not show: the database is now at the other end of a network. A page that makes 50 small queries one after the other waits 50 times.

And the door needs a look. A program connects with a line of settings, and if something is missing there, you may not hear about it. Try it with a PostgreSQL that has no TLS, in the network of the rehearsal:

```console {os="Linux, macOS"}
$ podman run -d --name database --network rehearsal_internet -e POSTGRES_PASSWORD=practice docker.io/library/postgres:18
$ podman run --rm --network rehearsal_internet docker.io/library/postgres:18 psql "host=database user=postgres password=practice" -c "SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()"
 ssl
-----
 f
(1 row)
```

It works, and that is the trouble. `f` stands for false: this connection is not encrypted, and nobody said so. By default, the library behind `psql` tries TLS first and goes on without it if that fails [9]. Add `sslmode=verify-full` to the text in quotation marks, and you get `server does not support SSL, but SSL was required`. With this setting, the program also checks the certificate and the name. It belongs into every line that leads to a rented database. End the trial with `podman rm -f -v database`.

Does Aimee need one? Not now. One program writes to it, the file is small, and a daily copy is enough, which we set up in chapter @operations. You rent a database when several servers must write to the same data, or when an hour without it costs more than a year of rent. Decision record 9 in `docs/decisions/` says so, with its reasons.

## Accounts and permissions: who may do what

At home, whoever wants your disk must come into your kitchen. At a provider, the password of your account is enough: with it, one can copy the disk, delete the server and order twenty new ones. The account is the most valuable thing you have there. The chapter ["Central Login and Administrator Accounts"](https://github.com/rbe/security-book/blob/main/chapters/central-login/content/central-login.md) of the Security Book gives the rule for it: one account to administer, another one for daily work. Carried over to the cloud:

| Who | May | Must not |
|---|---|---|
| owner of the account, with a second factor | everything, used a few times a year | be in daily use, or belong to a program |
| you, on an ordinary day | order and delete in one project | change the billing, or other projects |
| the pipeline ([next chapter](#chapter-delivery)) | deliver to one server | order or delete anything |
| the account `aimee` on the server | run its containers | administer the server |
| `aimeed` | read its notes, write its database | know a key of the provider |

It is least privilege again, on more floors. Make one *project* for each purpose, if your provider has them. Then an experiment cannot delete your real service, and its cost stands on a line of its own. Programs log in with *API tokens*, which know no second factor. Give each one its own, with as few rights as possible and with a date on which it ends.

Is `aimee` really no administrator? Ask on the server:

```console {os=Linux}
$ cat /etc/shadow
cat: /etc/shadow: Permission denied
```

SSH can be divided as well. Suppose a friend should see whether everything runs while you are on vacation, and nothing more. Make a second key with `ssh-keygen -t ed25519 -f ~/.ssh/aimee-look`, and add its public half to `~/.ssh/authorized_keys` on the server, with a rule in front:

```text
restrict,command="podman ps" ssh-ed25519 AAAA...
```

`command` says what this key starts, whatever the visitor asks for, and `restrict` switches off everything else that SSH can do [10]. `rehearsal/ssh-config` has an entry `server-look` for it. Your friend tries to read the settings and gets the list of containers:

```console {os="Linux, macOS"}
$ ssh server-look cat aimee/.env
CONTAINER ID  IMAGE                           COMMAND  ...
```

A key that only holds [the tunnel](#reach-it-without-making-it-public) open gets a rule of the same kind: `restrict,port-forwarding,permitlisten="8090",permitopen="127.0.0.1:8090",command="false"`. With it, port 8090 worked as before. For any other port, the server answered `administratively prohibited`.

## Scaling

A newspaper reports on Fenna's hives, and a thousand people want to look. **Scaling** means fitting the power to the demand, in both directions. A bigger server is *vertical* scaling. It needs a restart and no change to the program, and it ends at the biggest machine that you can rent. More servers side by side are *horizontal* scaling. That goes much further, and it has a condition: no server may keep anything that the others would need. For `aimeed`, that means a database server first, as in chapter @containers.

Before you scale, measure. `parts/load.go` lets a number of visitors search without a pause, for five seconds. We gave `aimeed` one processor, then two, and let 32 visitors loose on it, without Caddy in between. How many searches per second do you expect, and what does the second processor bring?

| Processors | Searches per second |
|---|---|
| 1 | 4,345 |
| 2 | 5,762 |

(Our test machine, 40 notes, all visitors on the same computer.) The second processor brought a third more, not twice as much. Is that Amdahl's law from chapter @faster? In part, perhaps: some work has to wait in line. But the 32 visitors ran on the same machine and wanted processors too, so the numbers also show how the two got in each other's way. Our measurement cannot separate these causes. For that, the visitors belong on a second computer.

Now the other side. If the thousand readers of the newspaper all search once a minute, that is 17 searches per second. The smallest server is bored. This is the usual result for a small project, and it is worth more than any plan for growth. What runs full first at a small server is mostly memory or disk, not the processor. `aimeed` took 37 MB in our rehearsal, and Caddy 50.

Many services offer to scale by themselves. That is comfortable, and it turns a flood of requests into a flood of cost. Always set the upper end.

## Estimate the bill, set a limit

Nearly every bill in the cloud consists of three kinds of lines: something per hour, something per amount, something per call. You can calculate it before you order, if you ask for two numbers for each line: a usual month, and the worst one. `prices/plan.tsv` does so for Aimee:

```text {file=prices/plan.tsv}
item	usual	worst	why
server small	1	1	always on
public address	1	1	one for the server
backup copies	10	10	GB
traffic out	5	32400	the worst: 100 Mbit/s without a pause
function	99	11160	every five minutes, at most 10 s each
```

Where does 32,400 come from? 100 Mbit are 12.5 MB, a month of 30 days has 2,592,000 seconds, and that makes 32,400 GB. It takes one person who downloads your page in a loop. For the function, five-minute steps make 8,928 calls in 31 days. Services charge for the time multiplied by the memory that you ordered. With 0.125 GB and at most 10 seconds each, the worst case is 11,160 GB-seconds.

The price list is invented, down to its currency: nobody charges in taler any more. The program `aimee-bill` in Go multiplies the two. Its core is one line, and it knows the part that is included:

```go {file=cmd/aimee-bill/bill.go}
// Cost returns the price of an amount in a month, in millionths.
func (p Price) Cost(amount int64) int64 {
	return max(0, amount-p.Included) * p.Micro
}
```

The prices are integers in millionths, because a second of a function costs far less than a cent, and floating-point numbers do not belong in a bill (chapter @numbers-and-text). Run `make`, and calculate with a limit of 20 taler:

```console {os="Linux, macOS"}
$ bin/aimee-bill prices/by-use.tsv prices/plan.tsv 20
  usual    worst
   5.00     5.00  server small
   1.00     1.00  public address
   0.80     0.80  backup copies
   0.00  2584.00  traffic out
   0.00     0.00  function
   6.80  2590.80  per month
The worst month is above your limit of 20.00
```

The left column is what everybody estimates. The right column is what people write about in forums. `prices/flat.tsv` belongs to a second invented provider, who charges more for the server, and slows it down after 20,000 GB instead of charging for more. Predict which one you would choose, then run it: 9.01 in a usual month, 9.34 in the worst one. For a private project, the higher price is the cheaper one.

### How to find the real prices

1. Open the price page of the provider, not an article about it. Many have a calculator too.
2. Choose the region and the currency first, because prices differ between regions. Look whether tax is included.
3. If a price is per hour, multiply by 730, the hours of an average month.
4. Look for what is not on the big sign: the public address, the disk, copies, traffic out, support.
5. Write each price into a copy of `prices/by-use.tsv`, with the date and the address of the page in its first line.

### An alarm is not a limit

Every provider can send you a mail when a sum is reached. Set that up first, before the first server, at half of what you would accept. But know what it does. The cost data come hours later: AWS, for example, updates its budgets up to three times a day and warns that you may exceed the threshold before the message arrives [11]. A budget at Google watches and stops nothing. In 2026, Google added a cap that pauses some services, and even that does not act at once and leaves servers and disks running [12]. So look for what is really limited:

| Limit | Who enforces it |
|---|---|
| fixed price, traffic slowed down | the provider, by contract |
| paid in advance, or a quota for servers | the provider, if it is offered |
| at most so many copies, seconds and calls | your settings for the service |
| `AIMEE_ASK_LIMIT`, 50 questions a day | Aimee, before a rented model is asked |

## Regions: where the data lies

A **region** is an area in which a provider has data centers, such as Frankfurt or Virginia. You choose it when you order, and at AWS, for example, nothing is copied to another region unless you arrange it [13]. Two things speak for a near one.

The first is physics. In glass fiber, light covers about 200,000 kilometers per second. From New York to Sydney and back, that makes 160 milliseconds at best [14], and no money buys a faster answer. A page that asks 50 times one after the other then takes eight seconds.

The second is the law. As soon as Aimee holds notes about other people, the GDPR applies in the EU: you need a contract with the provider for processing the data [15], and there are extra conditions if they leave the EU [16]. The place alone does not settle it. Under US law, a provider has to hand over data that it controls, whether they lie inside or outside the United States [17]. So ask also to whom the provider belongs. (This is no legal advice.)

"In Frankfurt" is seldom the whole answer either. Go through all the places where a note can lie:

| What | Ask |
|---|---|
| the disk of the server | which region? |
| copies and snapshots | the same region, or a second one on purpose? |
| logs of the provider, and mails with errors | how long, and where? |
| a rented AI model | in which country does it run, and what is kept there? |
| you, on a laptop in a train | is that copy encrypted? |

For Aimee in public, the list is short: the notes are invented. That is the reason why we may practice with them.

## Vendor lock-in: moving out again

**Vendor lock-in** means that leaving a provider has become so expensive that you stay, whatever happens to the prices. It grows quietly. Each convenient service with an interface of its own adds a thread:

| Easy to take along | Hard to take along |
|---|---|
| a container image | a workflow clicked together in the console |
| SQL, files in open formats | a database that exists only there |
| the plain function in `look.py` | a function full of the provider's own calls |
| your own domain name | an address under the provider's name |

You do not have to avoid the right column. Sometimes it saves you months, and never being able to use anything special has a price as well. But decide it, write down why, and know the way out. In the EU, the Data Act helps: a contract may demand at most two months of notice, the move should normally take no more than 30 days, and your data stay available for at least another 30 [18]. From 12 January 2027, switching itself may cost nothing any more [19].

A right to move is worth little if you have never tried it. For Aimee, all that matters is in one volume. On the server:

```console {os=Linux}
$ podman stop aimee_aimee_1
$ podman volume export -o data.tar aimee_data
```

`aimeed` has to stop first, so that the file does not change while it is being copied. Fetch the copy with `scp server:data.tar .`, and it is yours. The way in is the same backwards: on a new server, start Aimee once so that it makes its volume, stop it, and import. The exercise does this, and before that it deletes the old server.

### A checklist for choosing

Fill this in for two or three providers before you open an account:

| Question | A good answer |
|---|---|
| What does the worst month cost? | a number that you can pay |
| What stops the cost? | a fixed price or a cap, not only a mail |
| Which region, and to whom does the provider belong? | named, with a contract for processing data |
| How is the account protected? | second factor, tokens with few rights |
| Is there a firewall in front of the server? | yes, and it costs nothing |
| How do the data get out? | in a common format, tried out by you |
| What happens after you cancel? | a period for fetching, then deletion |

## Exercise: in public, and gone again

### Part A: your own rehearsal (55 minutes)

Go through "Run Aimee in public" with the practice server. Log in with `curl` or write a small script, and add a note about hive 7. Then prove three things: only ports 80 and 443 lead to Aimee; without a login, nobody reads a note; and `aimee` cannot administer the server.

For the visitor who tries port 8080, you need somebody in the network: `podman run --rm --network rehearsal_internet localhost/rented curl http://aimee.test:8080/`.

Then open the way home from [the section on tunnels](#reach-it-without-making-it-public), with the Aimee on your own computer. Prove that the server reaches it at port 8090, and that the visitor in the network does not.

### Part B: the limit (20 minutes)

Extend the plan by a language model on a `server large` in place of the small one. Then try the other way: the small server, and a rented model with 10 questions a day, at most 50. Which is cheaper with each of the two price lists, in a usual and in the worst month?

If you want to go to a real server, do part B with real prices first, and set up the alarm before you order.

### Part C: delete everything (20 minutes)

Export the data, and fetch it. Write down everything that would cost money, then delete the server:

```console {os="Linux, macOS"}
$ podman compose -f rehearsal/compose.yaml down
```

Is everything gone? Check it, delete what is left, and then move into a new, empty server with your `data.tar`.

### Part D: on your own (30 minutes)

You have an assistant's suggestion for a club of 30 people that wants to share photos: a cluster with three servers, a managed database, a load balancer. Write half a page: what do they need, at which height in the figure would you rent it, what does it cost in both columns, and how do they get out again?

At the end, write a note into your Aimee about what surprised you here, with the word "cloud" in it, so that you find it again.

<details>
<summary>Hints for the solution</summary>

**Part A.** The connections to the ports 8080 and 8090 are refused. For the login, `curl` needs `-c cookies.txt -d name=fenna --data-urlencode 'password=...'`, afterwards `-b cookies.txt`.

**Part B.** The line `question to a model` is in both price lists. 10 a day are 310 in a month, 50 a day 1,550. The large server costs 40 or 45, whether anybody asks or not. The questions cost 0.62 and 3.10 with the first list, 0.93 and 4.65 with the second. The traffic in the first list spoils the worst month either way.

**Part C.** `podman volume ls` still shows `rehearsal_disk`. Your notes are on it, as this proves:

```console {os="Linux, macOS"}
$ podman run --rm -v rehearsal_disk:/disk:ro docker.io/library/ubuntu:26.04 find /disk -name aimee.db
/disk/aimee/.local/share/containers/storage/volumes/aimee_data/_data/aimee.db
```

Delete it with `podman volume rm rehearsal_disk`. Then `sh rehearsal/begin.sh` gives you a new server. SSH warns loudly that its key has changed. This time you know why: `ssh-keygen -R '[127.0.0.1]:2222'` removes the old one. Prepare the server and bring everything there as before, but instead of making a user, start it, run `podman stop aimee_aimee_1`, then `podman volume import aimee_data data.tar` and `podman start aimee_aimee_1`.

**Part D.** Look for a finished service first. Nobody in the club wants to update servers.

</details>

### How to check your solution

- **A:** For the ports 8080 and 8090, the visitor's `curl` says "Could not connect". On the server, port 8090 says "Aimee has another address". Counter-check: end the first tunnel with Ctrl and C, and the server too gets "Could not connect". `/search` without the cookie gives the status 401.
- **B:** `aimee-bill` prints its table without a complaint for the variant with the second price list, the rented model and a limit of 20.
- **C:** After deleting, `curl -K rehearsal/visitor https://aimee.test/login` cannot connect, and `podman ps -a` and `podman volume ls` show nothing with `rehearsal`. On the new server, the note about hive 7 is there, and even your old cookie still works.
- **D:** Give your half page to somebody who has to pay. They should be able to name the worst month.

At a real provider, stopping is not deleting. AWS, for example, goes on charging for the disk and the fixed address of a stopped server [20]. Delete in this order: first the DNS entry, because the next customer gets your address, and your name would lead to their server. Then the server, its disks, snapshots, addresses, functions, and the API tokens. The counter-check is the bill: look at it after two days and again at the end of the month. Only a bill of zero proves that nothing is running.

## Summary

- The cloud is rented computers, by the hour and without a phone call. The provider takes over the lower layers. Accounts and data stay with you at every height.
- A function without a server suits short jobs that remember nothing. A service with a file on the disk wants a server.
- In public, one program in front speaks TLS and has the open ports. Everything else is reached only through it.
- What need not be public can stay at home. A tunnel or a VPN leads there, and it costs a computer that is always on and a key for each device.
- Rehearse first: the same commands, no bill, no audience.
- Estimate two months, the usual one and the worst. An alarm tells you about the damage, a limit prevents it.
- Measure before you scale. One small server carries more than most projects ever need.
- You can leave only if you have tried the way out. Deleting counts when the bill says so.

Fenna's hive 7 was treated on 14 August. The search showed the note on the telephone, in front of the hive, through a VPN from the laptop in the kitchen. Its lid stays open now. The gloves are still sticky.

### Review questions

1. What does a provider look after with a rented server, and what with a managed database?
2. Why does a function without a server not count its calls reliably?
3. `aimeed` listens on `0.0.0.0` in its container. Why can nobody reach it past Caddy?
4. Your budget alarm is set to 20. Can the bill be 200?
5. Why did the second processor not double the number of searches?
6. A provider says: "Your data are in Frankfurt." Which two questions do you still ask?

<details>
<summary>Answers</summary>

1. With the server: building, power and machine. With the database also the operating system, the database program, updates and copies. Accounts and data are your job in both cases.
2. Each call may get a fresh process, or one that was used before. Its memory lasts for an unknown time.
3. The container has no port on the server. Only containers in the same network can reach it, and there Caddy is the only other one.
4. Yes. The alarm comes hours later and stops nothing.
5. A part of the work cannot be divided, and here the visitors also took processor time from Aimee. To say how much each one counts, you would have to run the visitors on another computer.
6. For example: where are the copies and logs, and to which country's law is the provider subject?

</details>

### New terms

cloud, infrastructure as a service, managed service, serverless, tunnel, virtual private network, scaling, region, vendor lock-in. Short explanations are in the glossary (chapter @glossary).

### What comes next

You have now delivered Aimee by hand, with a dozen commands in the right order. That works once, on a quiet Saturday. Chapter @delivery hands the dozen commands to a machine that tests every change first, and that also knows the way back.

## Sources {-}

1. Peter Mell, Timothy Grance: "The NIST Definition of Cloud Computing", NIST Special Publication 800-145, September 2011, <https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf>
2. Cloud Native Computing Foundation, Serverless Working Group: "CNCF Serverless Whitepaper", <https://github.com/cncf/wg-serverless/tree/master/whitepapers/serverless-overview>
3. RFC 2606, "Reserved Top Level DNS Names", June 1999, <https://www.rfc-editor.org/rfc/rfc2606>
4. Caddy documentation, "Automatic HTTPS", <https://caddyserver.com/docs/automatic-https>, read in the source text at <https://github.com/caddyserver/website>
5. Pebble, README, <https://github.com/letsencrypt/pebble>
6. Let's Encrypt, "Rate Limits", <https://letsencrypt.org/docs/rate-limits/>, and "Staging Environment", <https://letsencrypt.org/docs/staging-environment/>, read in the source text at <https://github.com/letsencrypt/website>
7. OpenSSH, manual page sshd_config(5), "GatewayPorts", <https://man.openbsd.org/sshd_config.5>, read in the source text
8. WireGuard, "Conceptual Overview", <https://www.wireguard.com/>
9. PostgreSQL 18 documentation, libpq, parameter `sslmode`, <https://www.postgresql.org/docs/18/libpq-connect.html>, read in the source text
10. OpenSSH, manual page sshd(8), "AUTHORIZED_KEYS FILE FORMAT", <https://man.openbsd.org/sshd.8>, read in the source text
11. AWS documentation, "Managing your costs with AWS Budgets", <https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html>, read on 29 December 2026
12. Google Cloud documentation, "Manage spend cap budgets", <https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps>, state of 16 December 2026
13. AWS documentation, "AWS Regions and Availability Zones", <https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions-availability-zones.html>
14. Ilya Grigorik: "High Performance Browser Networking", chapter "Primer on Latency and Bandwidth", <https://hpbn.co/primer-on-latency-and-bandwidth/>
15. General Data Protection Regulation, Article 28, <https://gdpr-info.eu/art-28-gdpr/>
16. General Data Protection Regulation, Article 44, <https://gdpr-info.eu/art-44-gdpr/>
17. United States Code, title 18, section 2713, <https://www.law.cornell.edu/uscode/text/18/2713>
18. Regulation (EU) 2023/2854 (Data Act), Article 25, <https://www.springlex.eu/en/packages/data-act/data-act-regulation/article-25/>
19. Pinsent Masons, guide to the switching rules of the Data Act, <https://www.pinsentmasons.com/out-law/guides/switching-porting-rules-eu-data-act>
20. AWS documentation, "Amazon EC2 instance state changes", <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html>

Fenna, the hives, both providers and all prices are invented.
