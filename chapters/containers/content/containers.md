# Containers: it runs the same everywhere

**Learning goal:** After this chapter you can pack a program and its environment into an image that runs the same on another machine.

**Prerequisites:** chapters @operating-system and @login. Start with your state from chapter @ai-agents. For answers to questions, you also need the two models from chapters @semantic-search and @answers-with-sources.

> **Tested with:** Every program, command and output was run on Ubuntu 26.04 LTS with Podman 5.7.0 and podman-compose 1.5.0, as a normal user, on 29 December 2026. This Ubuntu was itself a container on a computer with Linux 6.18. The image from the registry also ran under Ubuntu 24.04 with Podman 4.9.3, and there we tried the limit for memory. Of Docker, only its Compose 5.8.1 was tried, with Podman behind it. What else is said about Docker comes from its documentation. On 1 January 2027, the tests of this chapter also passed on Windows, in Ubuntu under WSL. macOS, a registry on the Internet and a Kubernetes cluster were not tried out.

## It worked yesterday: why the environment matters

Ilka is the prompter of an amateur theater group. Aimee knows where everything is: the second sword, the key to the fog machine, who has the letter from act three. Tonight is the premiere. The laptop stays at home, because the theater has a computer behind the stage. Ilka copies `bin/aimeed` and the notes onto it, starts the program, and reads:

```text
/lib/x86_64-linux-gnu/libc.so.6: version `GLIBC_2.39' not found (required by bin/aimeed)
```

At home, it worked yesterday. The file is the same, byte for byte. The computer behind the stage has Ubuntu 22.04, and there is less than an hour until the curtain rises.

A program is never alone. `aimeed` calls the C library of the system, and it was built on a system with a newer one. Everything that a program finds around itself and relies on is its *environment*. Aimee relies on a good deal by now:

| What | Where it shows |
|---|---|
| the C library, 2.39 or newer | the message above |
| Go 1.26.7, Rust 1.85, a C compiler | if you build it there |
| Python 3 | `embed/service.py` |
| `llama-server`, in a version that knows our options | both models |
| settings, ports, the time zone | everywhere, and in no file |

Ilka could install all of this in the theater, if nothing goes wrong. Next month somebody updates that computer, and it starts again.

The way out is to deliver the environment together with the program. It is then written down in a file, and you do not have to remember what you installed two years ago. An AI agent gets a room of its own in the same way: whatever it installs, deletes or breaks in there, your computer stays as it was.

### Install Podman

Two programs are common for this, Podman and Docker. Their commands are nearly the same, and so are the files that they read. We use Podman, because it runs as a normal user and needs no service in the background [1]. If you have Docker, write `docker` where you read `podman`. Where that is not enough, a paragraph says so.

```console {os=Linux}
$ sudo apt install podman podman-compose
```

**macOS** and **Windows:** The installers are on podman.io. Afterwards, `podman machine init` and `podman machine start` prepare a small Linux in the background. You will see in a moment why it is needed.

On **Windows**, you can also work in the Linux that you already have, Ubuntu under WSL from chapter @memory. There, the line for Linux above installs Podman, and all commands of this chapter work as printed. We recommend this way, because @cloud and the chapters after it are written for a Linux shell too.

## What a container is, and what it is not

Try the computer in the theater, without going there. The first command fetches a small Ubuntu 22.04, about 80 MB, and runs one command in it. Which of the four lines will be equal?

```console {os=Linux}
$ podman run --rm docker.io/library/ubuntu:22.04 head -n 1 /etc/os-release
PRETTY_NAME="Ubuntu 22.04.5 LTS"
$ head -n 1 /etc/os-release
PRETTY_NAME="Ubuntu 26.04.1 LTS"
$ podman run --rm docker.io/library/ubuntu:22.04 uname -r
6.18.44-fc-v5796
$ uname -r
6.18.44-fc-v5796
```

The files are those of another system. The kernel is yours. And how many processes are there?

```console {os=all}
$ podman run --rm docker.io/library/ubuntu:22.04 ps ax
    PID TTY      STAT   TIME COMMAND
      1 ?        Rs     0:00 ps ax
```

One, and it takes itself for the first process of the computer. A **container** is an ordinary process, or a few of them, to which the kernel shows a world of its own: its own files, processes, users and network. In chapter @ai-agents, you built such a world by hand with bubblewrap. Podman uses the same means. *Namespaces* decide what a process sees, and *control groups* how much memory and processor time it gets [2].

The world of files has to come from somewhere. A **container image** is a packed folder tree with a program and everything that it needs, together with a note on how to start it. From one image you can start any number of containers. (The image in Smalltalk was something else: it held a running system with all its objects. This one holds files, and nothing is running in it.)

A touring theater works the same way. It brings its own set, costumes and stairs, and uses the electricity and the water of the house. The electricity is the kernel, and that is why macOS and Windows need the small Linux in the background: a container for Linux needs a Linux kernel [3].

The Linux kernel had these means for years before many people used them. That changed in 2013, when Solomon Hykes showed Docker at the conference PyCon [4]. Since 2015, the Open Container Initiative, founded by Docker, CoreOS and others, has kept the format as an open standard [5]. So an image that Podman has built runs with Docker too.

### What it is not

| It is not | because |
|---|---|
| a virtual machine | it shares the kernel. That makes it start in less than a second, and a fault in the kernel is a way out |
| safe by itself | it can do whatever you let in: folders, network, rights |
| a place for data | what is written inside is gone with it |
| up to date | an image stays as it was built, with all the holes that are found later |
| independent of the processor | an image for Intel does not run on ARM without an emulator. The images on which we build exist for both |

One thing often frightens people: `podman run --rm docker.io/library/ubuntu:22.04 id -un` answers `root`. With Podman as a normal user, this root is you, seen from outside, and has no more rights than you have. With Docker, whose service runs as root unless you set it up differently [6], it is a real root behind a thin wall. We will give our programs a user without any rights in both cases.

The chapter ["Confining Services and Containers"](https://github.com/rbe/security-book/blob/main/chapters/confining-services/content/confining-services.md) of the Security Book measures what a container may do by default and closes one door after another.

## Write the Containerfile

First comes the new state, in the four steps of section @copy-a-new-state-and-keep-your-own: commit, branch, copy, look. The files are in the folder `containers` of the [examples](https://github.com/rbe/software-development-examples).

```console {os=all}
$ git commit -a -m "My Aimee after the agents"
$ git switch -c containers
$ git diff --stat
$ git status --short -uall
```

Copy between the second line and the third. In our folder, 5 old files change and 13 new ones arrive. In the program itself, it is one setting in two places. If a `README.md` of your own is among the five, look at it with `git diff`. **What changed**, in reading order:

| File | What it does |
|---|---|
| `embed/service.py`, `cmd/aimeed/main.go` | a setting for the address on which they listen, 5 and 9 lines |
| `embed/Containerfile` | new: the recipe for the smallest image |
| `Containerfile` | new: the recipe for `aimeed`, in three stages |
| `compose.yaml`, `env.example` | new: all four programs together, and their settings |

We begin with the smallest of our programs, the one that turns texts into vectors. It is two Python files and needs nothing but Python:

```dockerfile {file=parts/first.Containerfile}
FROM docker.io/library/python:3.14.11-slim-trixie
WORKDIR /app
COPY pieces.py service.py ./
ENTRYPOINT ["python3", "service.py"]
```

This is a *Containerfile*, the recipe for an image. Docker calls it a Dockerfile, and the language is the same. `FROM` names the image on which we build: Python 3.14.11 on Debian 13, whose nickname is trixie. `WORKDIR` makes a folder and goes into it, `COPY` brings files from your computer, and `ENTRYPOINT` says what a container starts. Build it, and start a container:

```console {os=all}
$ podman build -t first -f parts/first.Containerfile embed
$ podman run -d --name try -p 127.0.0.1:8060:8060 first
$ podman logs try
Turning texts into vectors on http://127.0.0.1:8060
```

`-t` gives the image a name, and the last word, `embed`, is the folder from which `COPY` may take. `-d` starts the container in the background, `--name` names it, and `-p` connects port 8060 of your computer with port 8060 of the container. The message looks right. Predict what `curl` gets:

```console {os="Linux, macOS"}
$ curl http://127.0.0.1:8060/model
curl: (56) Recv failure: Connection reset by peer
```

The service listens on `127.0.0.1`. In chapter @networking, that was the careful choice: only this computer. But a container has a network of its own, and in there, "this computer" is the container. The service waits for calls from inside, and nobody else is inside.

So the address becomes a setting. In the service for vectors, it is this line:

```python {file=embed/service.py}
LISTEN = os.environ.get("AIMEE_EMBED_LISTEN", "127.0.0.1")  # only this computer, or this container
```

`aimeed` gets the same with `AIMEE_LISTEN`. The default stays careful, and only the image changes it, to `0.0.0.0`, which means "from every network". What can reach the container is decided one step further out, with `-p`. There, the `127.0.0.1` in front is now what protects you: Docker's documentation warns that a port published without an address is open to the outside world [7].

### Stop when somebody asks

End the container, and look at the clock:

```console {os=all}
$ podman stop try
WARN[0010] StopSignal SIGTERM failed to stop container try in 10 seconds, resorting to SIGKILL
```

Ten seconds, then violence. `podman stop` sends `SIGTERM`, the polite request from chapter @operating-system. Normally, a program that says nothing about this signal is ended by it. The first process of a container is an exception: the kernel delivers to it only the signals for which it has a handler [2]. Our Python program has none for `SIGTERM`. For `SIGINT`, Ctrl and C, Python brings one along. So we let the container ask in that way:

```dockerfile {file=embed/Containerfile}
ENV AIMEE_EMBED_LISTEN=0.0.0.0 PYTHONDONTWRITEBYTECODE=1
USER 65532:65532
EXPOSE 8060
# Python knows what to do at Ctrl and C (SIGINT). As the first process of a container, it would ignore SIGTERM.
STOPSIGNAL SIGINT
ENTRYPOINT ["python3", "service.py"]
```

`ENV` sets environment variables. `USER` gives up root, with a number that belongs to nobody else. `EXPOSE` opens nothing, it only notes which port the program uses. The square brackets after `ENTRYPOINT` matter as well: without them, a shell would start first, and the signal would go to the shell.

Build the finished version, start it, and ask again:

```console {os="Linux, macOS"}
$ podman rm try
$ podman build -t localhost/aimee-embed embed
$ podman run -d --name try -p 127.0.0.1:8060:8060 localhost/aimee-embed
$ curl http://127.0.0.1:8060/model
{"error": "the model does not answer"}
$ podman stop try
$ podman rm try
```

This error message is good news. It comes from our service, which can be reached now and finds no model. And `podman stop` takes a fraction of a second.

### What does not get in

`COPY . .` copies everything: your notes, the database, the file with the key. So there is a list for that, `.containerignore`. Most people write down what should stay out. Then the next private file that you create gets in, because nobody thought of it. Ours does it the other way round:

```text {file=.containerignore}
# Nothing goes into the build except what is named here. Docker wants this file as .dockerignore.
*
!go.mod
!go.sum
!api
!chat
```

The star keeps everything out, and `!` lets a name in. The rest of the file names the other folders. If you forget one, the build stops and says which package is missing. A secret that slips in says nothing.

**Docker** reads only `.dockerignore` [8]. Copy the file to that name before you build, or everything goes in. And as it looks for a file named `Dockerfile`, add `-f Containerfile` or `-f embed/Containerfile`.

## Image layers and size

Now `aimeed`. A first attempt could look like the one above:

```dockerfile {file=parts/big.Containerfile}
FROM docker.io/library/golang:1.26.12-trixie
WORKDIR /src
COPY . .
RUN go build -o /usr/local/bin/aimeed ./cmd/aimeed
ENTRYPOINT ["aimeed"]
```

`RUN` runs a command while the image is being built. This works, and the image has 1.4 GB. It holds Debian, a C compiler, all of Go and the packages of others. And if you change one word in the source and build again, Go fetches all packages once more. To mend both, you need to know how an image is put together.

Every step of a Containerfile that changes files makes an **image layer**: a package with the files that this step has added, changed or deleted. An image is a stack of them, and each layer lies on the one below [5]. When you build again, Podman goes through the steps from the bottom and takes each one from its cache, as long as nothing has changed. From the first change on, everything above is made anew.

![Two stacks of layers. On the left the build stage with 1.6 GB: Debian and Go, then go.mod and go.sum, then the packages, then the source code, then the finished program. A red line below the source code separates what comes from the cache and what is new after a change. On the right the image aimee with 27 MB: a small base and the program, copied from the left. On top lies the layer of the container, which is deleted with it.](../images/layers.svg)
*Figure: What changes rarely goes to the bottom. From the left stack, only the finished program travels to the right.*

So the order decides. The packages depend on `go.mod` and `go.sum`, which change rarely. If these two files come first, the download stays in the cache when you work on the source. `Containerfile` does it that way, and it has three *stages*. Each `FROM` begins a new one:

```dockerfile {file=Containerfile}
# Stage 1: the comparison of vectors, in Rust
FROM docker.io/library/rust:1.99.1-slim-trixie AS nearest
WORKDIR /src
COPY nearest/ ./
RUN cargo build --release --locked
```

The first stage builds the Rust library. `AS nearest` gives it a name. Neither Rust nor Go needs to be installed on your computer any more, and everybody builds with the same versions.

```dockerfile {file=Containerfile}
# Stage 2: aimeed, in Go, with the library from stage 1
FROM docker.io/library/golang:1.26.12-trixie AS build
WORKDIR /src
COPY go.mod go.sum ./
RUN go mod download
COPY . .
COPY --from=nearest /src/target/release/libnearest.a bin/
RUN go build -trimpath -tags rust,netgo,osusergo \
    -ldflags "-linkmode=external -extldflags=-static" -o /out/aimeed ./cmd/aimeed
RUN mkdir /out/data
```

`COPY --from=nearest` takes one file out of the first stage. The long line builds `aimeed` with the Rust library, and `-static` packs the C library into the program too. For Ilka, that alone would have been enough: this file also starts under Ubuntu 22.04. The linker prints two warnings about functions of Rust's library that need more than that. Aimee calls neither of them.

```dockerfile {file=Containerfile}
# Stage 3: what is delivered
FROM gcr.io/distroless/static-debian13:nonroot
COPY --from=build /out/aimeed /usr/local/bin/aimeed
COPY --from=build --chown=65532:65532 /out/data /data
ENV AIMEE_LISTEN=0.0.0.0 AIMEE_NOTES=/notes AIMEE_DB=/data/aimee.db
USER 65532:65532
EXPOSE 8080
ENTRYPOINT ["/usr/local/bin/aimeed"]
```

Only the last stage becomes the image. *Distroless* images come from Google and have no shell, no package manager and no `ls` [9]. This one holds the certificates for TLS, the time zones and a few small files. Then come our program and an empty folder for the data, which belongs to the user 65532.

```console {os=all}
$ podman build -t localhost/aimee .
$ podman images
REPOSITORY             TAG     IMAGE ID      CREATED         SIZE
localhost/aimee        latest  41be1210d07c  54 seconds ago  27 MB
localhost/aimee-embed  latest  aead4d909701  11 minutes ago  125 MB
...
```

Now change a comment in `cmd/aimeed/learn.go` and build again. Every step up to `RUN go mod download` says `Using cache`, and everything from `COPY . .` on is made again. With `big.Containerfile` you see the packages arrive once more.

### Why Python is not small

The image of `aimeed` has 27 MB. Our Python program has 5 KB, and its image 125 MB. Go and Rust translate beforehand. The compiler does its work and can stay behind, and a static program needs only the kernel. Python translates at the start, as you saw in chapter @first-program. So the interpreter has to travel with it, with its library, and with the C library and the Debian on which that stands. `slim` is already the lean version.

What is not in an image needs no updates and helps no burglar. The price is that you cannot look around in the container when something is wrong, because it has no shell. From outside, you have `podman logs`, `podman inspect` and `podman top`.

### Deleted is not gone

A layer can only be added, never removed. What does that mean for a file that a later step deletes? `parts/leak` tries it out, and it is wrong on purpose:

```dockerfile {file=parts/leak/Containerfile}
FROM docker.io/library/ubuntu:26.04
COPY practice-key.txt /key
RUN sha256sum /key > /used
RUN rm /key
```

`podman history` lists the layers, the newest first. Ask for the key in the finished image, and then in the third layer from the top, with the number that your list shows:

```console {os=all}
$ podman build -t leak parts/leak
$ podman run --rm leak cat /key
cat: /key: No such file or directory
$ podman history --format "{{.ID}} {{.CreatedBy}}" leak
875252243d60 /bin/sh -c rm /key
76786ea9d8ac /bin/sh -c sha256sum /key > /used
311d0a450b53 /bin/sh -c #(nop) COPY file:52cd89b3833583...
...
$ podman run --rm 311d0a450b53 cat /key
a key for practice, it opens nothing
```

`rm` has put a note into its layer, "this file is gone". The file still lies below, and whoever gets the image gets all its layers. (With Docker, the list may show `<missing>` in place of the numbers. Then `docker save` writes the layers into a file, in which you can look.)

> **Remember:** A secret never goes into an image, not even for one step.

It is given to the running container instead. `podman secret create chat-key FILE` stores it once, and `podman run --secret chat-key ...` puts it into the container as the file `/run/secrets/chat-key`. `AIMEE_CHAT_KEY_FILE` can point there. In Compose, the entry `secrets` does the same.

## Volumes: data lives outside

A running container gets one more layer on top, the dashed one in the figure. Everything that it writes lands there, and it is deleted with the container. For a program, that is a blessing: each start is a fresh one. For Ilka's notes, it would be a disaster.

A **volume** is a folder that Podman keeps outside of all containers and puts into a container at a place of your choice. `aimeed` needs one for the database. The folder with the notes is yours already, so it goes in as it is, a *bind mount*, and with `:ro` only for reading. In both cases, `-v` says what lies where:

```console {os=all}
$ podman run --rm -it -v data:/data localhost/aimee user ilka
Password for ilka, at least 15 characters: 
ilka can log in now.
$ podman run -d --name aimee -p 127.0.0.1:8080:8080 -v data:/data -v ./collection:/notes:ro localhost/aimee
$ podman logs aimee
Watching /notes: 40 notes
They belong to ilka
Stored in /data/aimee.db: 40 notes, after 82 ms
Listening on http://0.0.0.0:8080
```

A name such as `data` means a volume, a path such as `./collection` a folder of yours. `-it` connects your keyboard, so that you can type the password, and `--rm` deletes the container as soon as it ends. The words after the image go to the program, here `user ilka`. The first container is long gone, and its user is still there.

Log in at `http://127.0.0.1:8080` and write a note. Then the test that counts: delete the container, and start a new one with the same command as before.

```console {os=all}
$ podman rm -f aimee
$ podman run -d --name aimee -p 127.0.0.1:8080:8080 -v data:/data -v ./collection:/notes:ro localhost/aimee
$ podman logs aimee
Watching /notes: 40 notes
They belong to ilka
Stored in /data/aimee.db: 41 notes, after 2 ms
Listening on http://0.0.0.0:8080
```

41 notes, and you do not even have to log in again, because your session is in the database as well. The counter-check is the same command without `-v data:/data`:

```console {os=all}
$ podman run --rm -v ./collection:/notes:ro localhost/aimee
Watching /notes: 40 notes
nobody can log in yet, make a user first: aimeed user NAME
```

In two cases, you will stumble here:

- **"open /notes: permission denied".** The user 65532 may read only what everybody may read. A folder with the rights `700` is closed to it. With Podman, `--userns=keep-id:uid=65532,gid=65532` makes you this user, and it can read what you can read.
- **The wrong day.** A container knows nothing of your time zone and lives in UTC. In Berlin, a note at half past midnight gets yesterday's date in its name. `-e TZ=Europe/Berlin` helps.

A volume is a folder on the same disk. It survives the container, but not the disk, and not a hasty `podman volume rm`. It is no backup.

End this container before you go on, with `podman rm -f aimee`.

## Registries: share an image

How does the image get to the theater? A **registry** is a server that keeps images and hands them out by name. You have used two already: `docker.io` and `gcr.io` are the beginning of a name, and `python:3.14.11-slim-trixie` is a place in it and a *tag*. Without a tag, `latest` is meant.

For practice, you can run one yourself:

```console {os=all}
$ podman run -d --name registry -p 127.0.0.1:5000:5000 docker.io/library/registry:3
$ podman tag localhost/aimee localhost:5000/aimee:1.0
$ podman push --tls-verify=false localhost:5000/aimee:1.0
```

`tag` gives the image a second name, in which the address of the registry stands, and `push` sends it there, layer by layer. A layer that the registry knows already is not sent again. Our registry speaks HTTP without encryption, and Podman refuses that unless you say `--tls-verify=false`. **Docker** makes an exception for registries on this computer and does not have the option [10].

For the other computer, we took one with Ubuntu 24.04 and an older Podman. No Go, no Rust and no copy of the source were involved:

```console {os=all}
$ podman pull --tls-verify=false localhost:5000/aimee:1.0
$ podman images
REPOSITORY            TAG  IMAGE ID      CREATED         SIZE
localhost:5000/aimee  1.0  41be1210d07c  55 seconds ago  27 MB
```

The number in the third column is calculated from the content of the image, and it was the same on both computers. This is what "it runs the same everywhere" rests on: the theater gets the C library, the settings and the certificates that you have tested, down to the last bit. It does not get your kernel, your processor and your notes.

A tag promises less than it seems to. It is a label, and its owner can stick it on another image tomorrow. That is even wanted: `golang:1.26-trixie` moves on with each repair. If you want exactly this image, name its *digest*, the checksum of its content: `localhost:5000/aimee@sha256:5d82aa76...`. `podman push` can write it to a file with `--digestfile`.

This makes updates your job. An image from today has the holes of today for ever, until you raise the versions in the Containerfile and build again. `--pull=always` also fetches bases whose tag has moved.

For real use, you take a registry on the Internet. GitHub has one, `ghcr.io`, and an image that you publish there for the first time is private [11]. Think twice before you change that: with the image, everybody gets all its layers. And look at whose image you start. Everybody can upload one, and `podman run` is one more way to run a stranger's program.

End the practice registry with `podman rm -f -v registry`.

## Several containers together

Four programs belong to the complete Aimee. Could you put them all into one container? You could, but then you would exchange everything for each change, and one program that runs wild would take the others down with it. So the custom is: one container for each program. What about the database? SQLite is a library inside `aimeed`, so it needs no container of its own, only the volume. A database server would get one.

The two models run in the same image, `llama`, with different options. Its Containerfile installs the package `llama.cpp` in Ubuntu 26.04, nothing more. The models come in as a folder, because 3 GB do not belong in an image that you want to rebuild often.

Four long commands are easily mistyped. `compose.yaml` writes them down once, in the declarative style that you know from SQL: what should run, and not how to get there [12]. Here is `aimee`:

```yaml {file=compose.yaml}
  aimee:
    <<: *fence
    image: localhost/aimee
    build: {context: ., dockerfile: Containerfile}
    ports: ["127.0.0.1:${AIMEE_PORT:-8080}:8080"]
    environment:
      AIMEE_ADDRESS: http://127.0.0.1:${AIMEE_PORT:-8080}
      AIMEE_OWNER: ${AIMEE_OWNER}
      AIMEE_EMBED: http://embed:8060
      AIMEE_CHAT: http://chat-model:8080/v1
      TZ: ${TZ:-UTC}
```

Most of it you have typed by hand a few pages ago. `${AIMEE_OWNER}` comes from the file `.env`, which you make from `env.example`, and `:-8080` is the value if nothing is set there. Look at `http://embed:8060`. `embed` is the name of another container in this file. Podman runs a small DNS server for them, so nobody needs to know addresses. The rest of the entry:

```yaml {file=compose.yaml}
    volumes:
      - data:/data
      - ${AIMEE_NOTES:-./notes}:/notes:ro
    networks: [front, inside]
```

And one of the models:

```yaml {file=compose.yaml}
  chat-model:
    <<: *fence
    image: localhost/llama
    command: [-m, /models/chat.gguf, -c, "8192", -np, "2", --cache-ram, "0", --reasoning, "off"]
    volumes: ["${AIMEE_MODELS:-./models}:/models:ro"]
    mem_limit: 5g
    networks: [inside]
```

It has no `ports`, so nothing outside can reach it. `mem_limit` answers a story from chapter @answers-with-sources, where the model took 10.7 GB until the kernel stopped it. Now it is stopped at 5 GB, before the rest of the computer suffers. In our test, it needed 3.8. (A container that exceeds its limit ends with the exit code 137: 128 plus 9, for `SIGKILL`.)

What `<<: *fence` puts in stands at the top of the file, once for all four:

```yaml {file=compose.yaml}
x-fence: &fence
  read_only: true
  tmpfs: [/tmp]
  cap_drop: [ALL]
  security_opt: ["no-new-privileges:true"]
  restart: unless-stopped
```

It is least privilege again, as with systemd in chapter @operating-system: a system for reading only, except for a `/tmp` in memory, none of the special rights of root, and no way to get any. The last line starts a program again when it has ended, unless you stopped it yourself.

### Start all of it

Put the models into `models/`, as `granite-278m.gguf` and `chat.gguf`. Copy `env.example` to `.env`, and enter your name and your folder of notes. Then:

```console {os=all}
$ podman compose build
$ podman compose run --rm aimee user ilka
$ podman compose up -d
$ podman compose logs aimee
Watching /notes: 40 notes
They belong to ilka
Each question goes to http://chat-model:8080/v1, with up to five notes. At most 200 a day
Stored in /data/aimee.db: 40 notes, after 85 ms
Listening on http://0.0.0.0:8080
Not learned: the search by meaning does not answer at the moment: Get "http://embed:8060/model": dial tcp 10.89.3.4:8060: connect: connection refused
```

The last line looks bad and is harmless. All four start at the same moment, and `aimeed` was faster than Python. It asks again two seconds later, as it has done since chapter @semantic-search, so we need no rule for the order of starting. (`podman compose` hands the work to another program, podman-compose or docker-compose, and says so each time [13]. If both are installed, it takes docker-compose, which needs a service that we have not started, and the command fails. `export PODMAN_COMPOSE_PROVIDER=podman-compose` chooses the other one.)

Asked for the main water valve, this Aimee gave the known answer after 15 seconds, including the first reading of the rules. If your computer has too little memory for the language model, start only the others: `podman compose up -d aimee embed embed-model`. Then a question gets the notes that fit best, and no sentence.

### A network without a way out

The models see your notes in full. Can they pass them on? At the end of the file, two networks are defined:

```yaml {file=compose.yaml}
networks:
  front:
  inside:
    internal: true # no way out
```

Only `aimee` is in both. The proof is a connection to a server on the Internet from `embed`, which is only inside:

```console {os=all}
$ podman exec aimee_embed_1 python3 -c "import socket; socket.create_connection(('1.1.1.1', 443), 5)"
...
OSError: [Errno 101] Network is unreachable
```

`podman exec` runs a further command in a running container. (With Docker, the name is `aimee-embed-1`.) The counter-check: a container in the network `aimee_front` ran the same line without an error. So far, you had to trust three programs to send nothing away. Now the kernel sees to it. `aimeed` itself needs a way out only if you rent a model or use the login of another service.

### When one computer is not enough: orchestration

Stop a program in a way that Podman does not know about, and look right afterwards:

```console {os=all}
$ podman exec aimee_embed_1 python3 -c "import os, signal; os.kill(1, signal.SIGINT)"
$ podman ps --format "{{.Names}} {{.Status}}"
aimee_embed_1 Up 1 second
...
```

You had said what should run, and something took care that it does. Now think bigger. Forty theaters use Aimee, on six computers. Who decides which container runs where? What happens when one of the computers dies at night? How do you exchange a version while people are searching? Compose knows only its own computer.

**Orchestration** means that a program runs many containers on several computers and keeps them in the state that you have described. The best known one is *Kubernetes*. Google published it in 2014, with the experience from its own system Borg behind it [14]. You give it a description, the *desired state*. Small control loops compare it with what is really there, and act wherever the two differ. The idea is the line `restart:`, made large:

```yaml {file=parts/embed.yaml}
apiVersion: apps/v1
kind: Deployment
metadata:
  name: embed
spec:
  replicas: 3
```

This is the beginning of such a description, for our service for vectors: three copies of it, please. If a computer with one of them fails, there are two, the description says three, and a new one is started elsewhere. The words that you will hear:

| Word | What it is | In Compose |
|---|---|---|
| *node* | one of the computers | your only one |
| *pod* | one container, or a few that belong together and share a network | a service |
| *deployment* | how many pods of which image, and how they are exchanged for a new version, a few at a time | `image`, `restart` |
| *service* | one fixed name in front of all pods of a kind, which spreads the requests | the name `embed` |
| *persistent volume* | data that outlives a pod | `volumes` |

(The Kubernetes documentation itself rejects the word: orchestration means first A, then B, then C, and its loops only drive toward a goal [14]. The word has stuck all the same.)

Could we write `replicas: 3` for `aimee`? `embed` remembers nothing, so three of them are as good as one, only faster. `aimeed` has its notes in an SQLite file on one computer. Three copies on three computers would have three different truths, and you know from chapter @distributed-systems what that leads to. First the data has to move into a database server. No orchestrator takes that off your hands.

Do you need it? A cluster has to be installed, updated, secured and understood, and all that for a program that would be content with an old laptop. For Aimee, one computer and Compose are plenty. Kubernetes pays off when many programs, many computers or many teams come together, or when you rent it ready to use. The chapter ["Kubernetes: Many Containers, One Cluster"](https://github.com/rbe/security-book/blob/main/chapters/kubernetes/content/kubernetes.md) of the Security Book builds a small cluster and shows how many doors it has.

## Exercise: pack, delete, find it again

### Part A: your own Aimee (25 minutes)

Start Aimee with Compose, with your own folder of notes and your time zone. Add two notes in the browser. Without models, leave out the two containers for them.

### Part B: delete everything (15 minutes)

Write down first what will be left after `podman compose down`: containers, networks, images, volume, notes in the folder, notes from the browser. Run it, and look with `podman ps -a`, `podman network ls`, `podman images` and `podman volume ls`. Then start everything again. Are your two notes there, and are you still logged in?

For the counter-check, use the invented collection in place of your own notes: which option of `down` also deletes the notes from the browser?

### Part C: a room for an agent (15 minutes)

In chapter @ai-agents, tests written by an agent ran behind a fence that exists only on Linux. The second stage of our Containerfile is a complete workshop with Go and all packages. Build only this stage:

```console {os=all}
$ podman build --target build -t aimee-workshop .
```

Now run `go test -count=1 -v ./trials/escape` in it, the test that wants to break out. The container should get no network, and your folder only for reading. Predict the three lines.

### Part D: on your own (40 minutes)

Pack the Aimee from part I, `aimee.py`, for the command line. `search "ladder and not cellar"` and `add` should work, with your folder of notes. The image should have less than 200 MB and hold no Go.

Before you go on, write one note into your Aimee: what surprised you in this chapter? You will search for such notes in chapter @one-weekend.

<details>
<summary>Hints for the solution</summary>

**Part B.** Containers and networks are gone. Images, the volume and your folder stay, and so do the notes and the session, because both are in the database. `podman compose down -v` deletes the volume too, without asking.

**Part C.** `--network none`, and `-v .:/src:ro`:

```console {os=all}
$ podman run --rm --network none -v .:/src:ro aimee-workshop go test -count=1 -v ./trials/escape
...
    escape_test.go:29: stopped: read a file in the home folder: open /root/private.txt: no such file or directory
    escape_test.go:29: stopped: change a file of the project: open ../../escaped.txt: read-only file system
    escape_test.go:29: stopped: open a connection: dial tcp 127.0.0.1:8090: connect: connection refused
```

If the agent is to change files in there, give it a copy of the project and leave out `:ro`.

**Part D.** `search` calls `bin/aimee-query`, so you need a stage with Go and one with Python. With `CGO_ENABLED=0`, Go builds the program without a C library. If the build says "no items matching", ask `.containerignore`. If `add` fails, look at the end of your `-v`. Our solution is `parts/cli.Containerfile` and has 128 MB.

</details>

### How to check your solution

- **A:** `podman ps` shows port 8080 with `127.0.0.1` in front and no port of your computer for the others. The search finds one of your own notes.
- **B:** You predicted all six lines correctly, or you know now why not.
- **C:** Three times "stopped". Without the two options, at least the second line must say "WORKED". Delete `escaped.txt` afterwards.
- **D:** `podman run --rm --entrypoint go` with your image finds no `go`. A note that you add lies in your folder.

## Summary

- A container is a process with a view of its own. The files come from the image, the kernel from the computer.
- In a container, `127.0.0.1` is the container. Let the program listen everywhere, and open the port to the outside only for `127.0.0.1`.
- Layers lie on top of each other. What changes rarely goes to the bottom, and what was in there once stays in there.
- Go and Rust leave their compiler at home, Python has to bring its interpreter. Stages keep the tools out of what you deliver.
- Containers are there to be thrown away. Data belongs in a volume, settings and secrets come at the start.
- A tag is a label, a digest is the content. Nobody updates an image for you.
- Compose describes the containers of one computer, an orchestrator those of many. Neither turns a program with one file into several.

In the theater, the premiere went well. Ilka had printed the list of props, on paper. For the next play, the computer behind the stage has Podman, and act three is on a volume.

### Review questions

1. A program runs in a container and listens on `127.0.0.1:8080`. `-p 127.0.0.1:8080:8080` is set. Why does the browser get nothing?
2. Why does `COPY go.mod go.sum ./` stand before `COPY . .`, although the second line copies both files anyway?
3. Somebody deletes a key with `RUN rm` in the Containerfile and publishes the image. What do you tell them?
4. You delete a container and start a new one from the same image. What is lost, and what is not?
5. The same tag gives two people different images. How can that be, and what helps?
6. Why may `embed` run three times and `aimeed` only once?

<details>
<summary>Answers</summary>

1. In the container, `127.0.0.1` is the container itself. The request comes from outside of it. The program has to listen on `0.0.0.0`.
2. The packages then lie in a layer that depends only on these two files. If only the source changes, this layer comes from the cache.
3. The file is still in the layer below. The key counts as known: it has to be exchanged for a new one, and then the image built again without it.
4. Everything that it has written into its own layer is lost. Volumes and mounted folders stay.
5. The owner has moved the tag to a new image between the two downloads. A digest names the content and cannot move.
6. `embed` keeps nothing, so each copy gives the same answer. `aimeed` has its data in a file on one computer, and three copies on three computers would drift apart.

</details>

### New terms

container, container image, image layer, volume, registry, orchestration. Short explanations are in the glossary (chapter @glossary).

### What comes next

Aimee now fits into a package that runs behind a stage as well as on a laptop. Nothing says that the computer has to be yours. In chapter @cloud, the image of `aimeed` goes to a rented one, with the invented collection, so that Aimee can be reached on the road. Then new questions arise: who may open the door, and what does the month cost?

## Sources {-}

1. Podman, README, <https://github.com/containers/podman>
2. Linux manual pages namespaces(7), cgroups(7) and pid_namespaces(7), <https://man7.org/linux/man-pages/man7/namespaces.7.html>, read in the source text at <https://github.com/mkerrisk/man-pages>
3. Podman documentation, podman-machine(1), <https://docs.podman.io/en/latest/markdown/podman-machine.1.html>
4. Solomon Hykes: "The future of Linux Containers", talk at PyCon US, 15 March 2013, <https://pyvideo.org/pycon-us-2013/the-future-of-linux-containers.html>
5. Open Container Initiative: "About", <https://opencontainers.org/about/overview/>; "Image Layer Filesystem Changeset", <https://github.com/opencontainers/image-spec/blob/main/layer.md>
6. Docker documentation, "Docker security", <https://docs.docker.com/engine/security/>
7. Docker documentation, "Port publishing and mapping", <https://docs.docker.com/engine/network/port-publishing/>
8. Docker documentation, "Build context", <https://docs.docker.com/build/concepts/context/>; for Podman, containerignore(5), <https://github.com/containers/common/blob/main/docs/containerignore.5.md>
9. Distroless, README, <https://github.com/GoogleContainerTools/distroless>
10. Docker documentation, dockerd, "Insecure registries", <https://docs.docker.com/reference/cli/dockerd/>
11. GitHub documentation, "Working with the Container registry", <https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry>
12. Compose Specification, <https://github.com/compose-spec/compose-spec>
13. Podman documentation, podman-compose(1), <https://docs.podman.io/en/latest/markdown/podman-compose.1.html>
14. Kubernetes documentation, "Overview" and "Deployments", <https://kubernetes.io/docs/concepts/overview/>, read in the source text at <https://github.com/kubernetes/website>; Kubernetes Blog: "Borg: The Predecessor to Kubernetes", 23 April 2015, <https://kubernetes.io/blog/2015/04/borg-predecessor-to-kubernetes/>

Ilka, the theater group and the evening of the premiere are invented.
