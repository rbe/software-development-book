# The operating system: processes, files, rights

**Learning goal:** After this chapter you can watch a running program and explain which files, rights and processes it uses.

**Prerequisites:** chapters @source-to-machine and @faster, with your folder `aimee`, its `Makefile` and `collection`. You need Go, Rust with Cargo and Python. [The section on system calls](#system-calls-asking-the-kernel) installs `strace`.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS on a 64-bit PC with Linux 6.18, Go 1.26.8, Rust 1.93.1, Python 3.14.4, strace 6.19 and GNU Make 4.4.1. The service ran under systemd 259 in a container, not on a machine that was started normally. On 1 January 2027, the programs also passed their tests on macOS, on Windows and in Ubuntu under WSL. What needs Linux, such as strace, ran only there. What is said about services and rights on macOS and Windows comes from the manuals. State: December 2026.

## Who is allowed to read this? What the operating system decides

There is one old computer in the hall, and you share it with Wim, who lives upstairs. So that both of you can use Aimee, the notes lie in a folder that belongs to no home folder, `/srv/aimee`. On Thursday you add one:

```console {os=Linux}
$ sudo useradd --create-home wim
$ sudo mkdir /srv/aimee
$ sudo chown you /srv/aimee
$ python3 aimee.py --notes /srv/aimee add 2026-09-10 Wim turns sixty on Saturday. Not a word to Wim.
Noted in 2026-09-10-wim-turns-sixty-on.txt
Notes so far: 1
```

The first three commands build the scene on your own machine. `useradd` makes a user account for Wim, and `chown` gives the folder to you. Write your own user name instead of `you`, here and in the whole chapter.

On Friday morning, Wim thanks you for the cake. There is no cake yet. Did somebody break into your account? `sudo -u wim` runs a command as Wim, so try what Wim could do:

```console {os=Linux}
$ sudo -u wim cat /srv/aimee/2026-09-10-wim-turns-sixty-on.txt
2026-09-10 Wim turns sixty on Saturday. Not a word to Wim.
```

Nobody broke in. The system was asked whether Wim may read this file, looked it up, and the answer was yes. Aimee had saved the note with the usual rights, and usual means that everybody on this computer may read it.

Who was asked? An operating system is a large collection of programs, but the decision falls in one of them, the **kernel**. It is started first, runs until the computer is switched off, and is the only one that works with the hardware directly: disk, memory, network. All others, Aimee and `cat` included, must ask it. Linux is, strictly speaking, the name of a kernel. macOS and Windows each have their own.

Soon you will run a service of your own, and nobody but you will look when it stops at night. Programs from an AI are a second reason to know the kernel. You cannot foresee everything that such a program will do, but you can decide beforehand what it is *able* to do. The kernel keeps to that, whatever the program contains.

By the end of the chapter, Aimee notices new notes by itself, and Wim learns nothing more.

## Programs and processes

To watch a running program, we need one that does not finish at once. It is called `aimeed`. The `d` stands for *daemon*, the old Unix name for a program that works in the background. It watches the folder of notes and says what is new, changed or deleted.

### A program that looks again and again

The watching part gets a package of its own, `watch`, because the next chapters build on it. The central function takes one look at the folder. Its result, a `State`, is a map from the name of each note to its size and the time of its last change:

```go {file=watch/watch.go}
	state := State{}
	for _, file := range files {
		name := file.Name()
		if ext := filepath.Ext(name); ext != ".txt" && ext != ".md" {
			continue
		}
		info, err := file.Info()
		if errors.Is(err, fs.ErrNotExist) {
			continue // deleted a moment ago
		}
		if err != nil {
			return nil, err
		}
		state[name] = Stamp{info.Size(), info.ModTime().UnixNano()}
	}
	return state, nil
```

This is the end of `Look(folder)`. Before it, `os.ReadDir` lists the files. Look at `fs.ErrNotExist`. Between the list and the question about one file, another program may delete that file. While `aimeed` runs, others run too, and it has to expect that.

`Compare(old, now)` takes two such states and returns the differences, sorted by name. The third function repeats the two:

```go {file=watch/watch.go}
	for {
		select {
		case <-ctx.Done():
			return nil
		case <-time.After(every):
		}
		now, err := Look(folder)
		if err != nil {
			return err
		}
		for _, change := range Compare(old, now) {
			report(change)
		}
		old = now
	}
```

`select` waits for whichever comes first: the wish to stop, `ctx.Done()`, or the end of the pause, `time.After(every)`. The arrow `<-` belongs to Go's channels, which [the next chapter](#chapter-concurrency) explains. For now, read it as "wait for". `report` is a function that the caller hands over, so this package decides what has changed and `main` decides what to do about it.

Asking at intervals like this is called *polling*. The kernel can also report changes by itself. On Linux that is called inotify, and it needs no pause, but it works differently on each system and misses changes that other computers make on a shared network folder [1]. Two seconds of delay are fine for notes, and the same code runs everywhere.

Now bring the service into your folder. Commit your own work first and make a branch, as in chapter @source-to-machine:

```console {os=all}
$ git commit -a -m "My state before the service"
$ git switch -c service
```

Copy the folders `watch`, `cmd/aimeed` and `deploy` and the files `Makefile`, `README.md` and `.gitignore` from the folder `operating-system` of the repository [software-development-examples](https://github.com/rbe/software-development-examples), and look at what was replaced:

```console {os=all}
$ git diff --stat
 .gitignore |  2 ++
 Makefile   | 12 ++++++------
 README.md  | 12 +++++++++++-
 3 files changed, 19 insertions(+), 7 deletions(-)
```

Your target `check` is missing in the `Makefile` again, so put it back. **What changed**, in reading order:

| File | What it does |
|---|---|
| `watch/watch.go` | new: the three functions from above, 93 lines |
| `cmd/aimeed/main.go` | new: settings, signals and the output, 49 lines |
| `Makefile` | builds `bin/aimeed` beside the rest |

Read the first two once from top to bottom. Then build, and start the service with your own folder of notes:

```console {os="Linux, macOS"}
$ make
$ bin/aimeed
Watching notes: 0 notes
```

The number is yours, and the prompt does not come back. Open a second terminal, go to `aimee`, and add a note there. Within two seconds, the first one shows `new:` and its name.

**Windows:** Build with `go build -o bin/ ./cmd/aimeed` and start `bin\aimeed.exe`. From here on, the easiest way to follow is the Linux inside Windows from chapter @memory, WSL.

### Program and process

`bin/aimeed` is a file. It lies on the disk and does nothing. When you start it, the kernel makes a **process** of it: a program that is running, with its own memory, its open files and a user in whose name it works. Start the same file twice and you have two processes. Ask for them in the second terminal, while the first keeps running:

```console {os=Linux}
$ ps -C aimeed -o pid,ppid,user,rss,args
    PID    PPID USER       RSS COMMAND
   1480    1391 you       2628 bin/aimeed
```

**macOS:** `-C` means something else there. Use `ps -ax -o pid,ppid,user,rss,command` and look for the line.

| Column | Meaning |
|---|---|
| `PID` | the number of the process, given by the kernel |
| `PPID` | the number of its *parent*, the process that started it |
| `USER` | in whose name it runs. This decides about its rights |
| `RSS` | how much memory it has in use, in KiB |

The parent here is the program that reads your commands. It has a parent too, and so on up to the process with the number 1, the first one the kernel started.

Each process sees only its own memory. The same address in two processes leads to two different places, and the pointer that ran wild in chapter @memory can ruin its own process but not the one beside it. This is **virtual memory**: the addresses in a program are not places in the memory chips. The kernel keeps a table for each process, and the processor looks up in it where a piece of memory really lies, at every access. A process that uses an address without an entry is stopped, on Linux with the message `Segmentation fault`. When a process ends, the kernel takes back its memory and closes its files.

Linux shows what the kernel knows about a process as files under `/proc`. `pgrep` finds the number for us:

```console {os=Linux}
$ ls -l /proc/$(pgrep aimeed)/cwd /proc/$(pgrep aimeed)/exe
lrwxrwxrwx 1 you you 0 ... /proc/1480/cwd -> /home/you/aimee
lrwxrwxrwx 1 you you 0 ... /proc/1480/exe -> /home/you/aimee/bin/aimeed
```

`$( )` runs the command inside and puts its output there. `cwd` is the folder in which the process works, and it explains why the program found `notes` without a full path. The folder `/proc/1480/fd` lists the open files. A process knows each of them by a small number, its **file descriptor**. Three are there from the start: 0 is standard input, 1 standard output and 2 standard error, which you know from chapter @files-and-errors. The number counts only in this process, and it may also stand for a pipe or a connection to another computer. There is a limit to how many a process may hold, so a program that never closes its files gets stuck one day.

### Ending a process

You can press Ctrl and C in the first terminal. From the second one, `kill` does it. Despite its name, it sends a **signal**, a short message that the kernel delivers to a process, and without an option that is `SIGTERM`: please stop. Predict what the first terminal will show, then do it twice, with a new start in between:

```console {os="Linux, macOS"}
$ kill $(pgrep aimeed)
$ kill -9 $(pgrep aimeed)
```

The first time, `aimeed` prints `Stopped.` and ends with exit code 0. The second time it says nothing, and your terminal reports `Killed`. `-9` sends `SIGKILL`, which a program can neither catch nor ignore [2]. The kernel removes the process without asking it, and a file that is half written then stays half written. So try without `-9` first.

These lines in `main` are what makes `aimeed` stop politely:

```go {file=cmd/aimeed/main.go}
	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer stop()
	if err := run(ctx, folder, every); err != nil {
		log.Fatal(err)
	}
	fmt.Println("Stopped.")
```

`NotifyContext` turns the two signals into the end of `ctx`, a *context*: a value that is passed from function to function and says when to stop. `os.Interrupt` is Ctrl and C. The loop in `watch` notices it at its `select` and returns.

Files, processes and rights look so similar on Linux and macOS because both follow the same model. Ken Thompson wrote the first *Unix* at Bell Labs for a small computer with 8K words of memory, and Dennis Ritchie made the language C for it. In 1973, the kernel was rewritten in C [3], and from then on it could move from one kind of computer to the next. In August 1991, Linus Torvalds announced a kernel of the same kind on the internet, "just a hobby", nothing big and professional [4]. That was Linux. A few months later, it was under a license that allows everybody to change it, and a great many people have done so since.

## System calls: asking the kernel

How does a program ask the kernel? In chapter @source-to-machine, you saw that a program is a sequence of machine instructions. One of them is special. It hands over to the kernel, with a number for the request and a few values. Such a request is a **system call**. Opening a file is one, and so are writing, starting a process and asking for more memory.

On Linux, `strace` shows the system calls of a process [5]:

```console {os=Linux}
$ sudo apt install strace
```

**macOS, Windows:** There is no `strace`. Windows has Process Monitor from Microsoft, which shows accesses to files and new processes in a window [6]. On macOS, the simplest way is a Linux in a virtual machine.

### Three languages, one question

In chapter @files-and-errors, you wrote the same program in three languages: `title` prints the first line of a file. Do the three ask the kernel for the same thing? Build two of them and make a file that nobody may read, not even you. `chmod 0` takes away all rights:

```console {os=Linux}
$ go build -o title-go title.go
$ rustc --edition 2024 -o title-rs title.rs
$ cp collection/2026-08-30-bins.txt locked.txt
$ chmod 0 locked.txt
$ python3 title.py locked.txt
Skipped: locked.txt: [Errno 13] Permission denied: 'locked.txt'
$ ./title-go locked.txt
Skipped: open locked.txt: permission denied
$ ./title-rs locked.txt
Skipped: locked.txt: Permission denied (os error 13)
```

Three wordings of one refusal. Now look below them. `-f` follows all threads of a process, which are explained in [the next chapter](#chapter-concurrency), and `-e trace=openat` shows only the call that opens files. `strace` writes to standard error, so `2>&1` sends that the same way as the normal output, and `grep` keeps the lines with `openat(` and `locked`:

```console {os=Linux}
$ strace -f -e trace=openat python3 title.py locked.txt 2>&1 | grep 'openat(.*locked'
openat(AT_FDCWD, "locked.txt", O_RDONLY|O_CLOEXEC) = -1 EACCES (Permission denied)
$ strace -f -e trace=openat ./title-go locked.txt 2>&1 | grep 'openat(.*locked'
[pid  1321] openat(AT_FDCWD, "locked.txt", O_RDONLY|O_CLOEXEC) = -1 EACCES (Permission denied)
$ strace -f -e trace=openat ./title-rs locked.txt 2>&1 | grep 'openat(.*locked'
openat(AT_FDCWD, "locked.txt", O_RDONLY|O_CLOEXEC) = -1 EACCES (Permission denied)
```

It is the same question, character for character. `O_RDONLY` means "only for reading", and `EACCES` is the kernel's name for "permission denied". Python makes an exception of it, Go an error value, Rust a result.

![Three programs in three languages stand above a dashed line. Each sends the call openat across it to the kernel. The kernel checks who is asking and what this user may do. It answers with a number for the open file or with the error EACCES. Only the kernel reaches the disk.](../images/system-call.svg)
*Figure: The rights are checked below the line. No program gets past it, whatever language it is written in.*

This is why rights help against programs that you do not trust. A generated program may forget a check or leave it out. The check in the kernel is not in its code, so it cannot leave that one out.

Now the counter-check. Give yourself the right to read, and watch the program in Go again:

```console {os=Linux}
$ chmod 600 locked.txt
$ strace -f -e trace=openat,read ./title-go locked.txt 2>&1 | grep -A 2 'openat(.*locked'
[pid  1344] openat(AT_FDCWD, "locked.txt", O_RDONLY|O_CLOEXEC) = 3
[pid  1344] read(3, "Bins\n\nBin day is Thursday now. P"..., 512) = 56
[pid  1344] read(3, "", 456)            = 0
```

The answer is now 3, the first free file descriptor. `read` uses it and gets 56 bytes, then 0, which means the end of the file. `-A 2` makes `grep` show two more lines after each match.

> **Remember:** Whatever a program does outside its own memory, it does through a system call. If you want to know what it really does, look there. Its comments and its author can be wrong.

## Files and permissions

Back to the hall. What exactly allowed Wim to read the note?

```console {os="Linux, macOS"}
$ ls -l /srv/aimee
total 4
-rw-r--r-- 1 you you 59 ... 2026-09-10-wim-turns-sixty-on.txt
```

The file has an *owner* and a *group*, here both `you`. A group is a list of users, and most Linux systems give each user one of the same name. In front stand the **file permissions**: after the first character, which marks the kind of file, come three letters each for the owner, the group and all others. `r` is reading, `w` writing, `x` starting it as a program. So the owner may read and write, and everybody else may read.

The kernel takes exactly one of the three [7]. If the process belongs to the owner, the first counts. If not, but it is in the group, the second. Otherwise it is the third. Wim is among the others, finds an `r`, and reads.

`chmod` changes the rights, and it usually takes them as numbers: 4 for `r`, 2 for `w`, 1 for `x`, added up. `600` is reading and writing for you and nothing for anybody else:

```console {os=Linux}
$ chmod 600 /srv/aimee/2026-09-10-wim-turns-sixty-on.txt
$ sudo -u wim cat /srv/aimee/2026-09-10-wim-turns-sixty-on.txt
cat: /srv/aimee/2026-09-10-wim-turns-sixty-on.txt: Permission denied
$ sudo -u wim ls /srv/aimee
2026-09-10-wim-turns-sixty-on.txt
```

The content is safe, the name of the file is not, and it gives away the whole secret. The next note will also be readable for everybody again, because each new file starts with the usual rights. (A setting called *umask* says what is usual.) The right place for the lock is the folder.

### Rights on a folder mean something else

| Letter | On a file | On a folder |
|---|---|---|
| `r` | read the content | list the names |
| `w` | change the content | add, rename and **delete** files |
| `x` | start it as a program | pass through to what is inside |

The second row surprises many people. Deleting a file changes the folder, so it is the folder that is asked. Prove it with a note for which Wim has no rights at all, in a folder where everybody may write:

```console {os=Linux}
$ mkdir /srv/aimee/open
$ chmod 777 /srv/aimee/open
$ echo "Nobody may read this." > /srv/aimee/open/secret.txt
$ chmod 600 /srv/aimee/open/secret.txt
$ sudo -u wim cat /srv/aimee/open/secret.txt
cat: /srv/aimee/open/secret.txt: Permission denied
$ sudo -u wim rm -f /srv/aimee/open/secret.txt
$ ls /srv/aimee/open
```

Gone, without having been read. `chmod 777` appears in many answers on the web, and in those of AI models that learned from them, as the cure for "Permission denied". It does cure the message, by letting everybody do everything. The better question is always which user needs which right.

For Aimee that is easy. You need everything, Wim needs nothing:

```console {os=Linux}
$ rmdir /srv/aimee/open
$ chmod 700 /srv/aimee
$ sudo -u wim ls /srv/aimee
ls: cannot open directory '/srv/aimee': Permission denied
```

Without the `x` on the folder, no path through it works, whatever rights the files inside have. New notes are now protected as well.

One user is exempt from all this. *root*, the administrator, may read and change everything, and `sudo` runs a command as root:

```console {os=Linux}
$ sudo ls /srv/aimee
2026-09-10-wim-turns-sixty-on.txt
```

Whoever may use `sudo` on your computer can read your notes. Rights separate the users of a running system from each other. They do not help against its administrator, nor against somebody who takes the disk home. Encryption helps there.

**macOS:** Owner, group and `chmod` work the same way.

**Windows:** Files have no such three groups. Each has a list of users and groups with their rights, an *access control list*. `icacls NAME` shows it [8]. The idea is the same: the system decides, and it decides by user.

## Environment variables and settings

`aimeed` looks for `notes` in the folder where it was started. Now it should watch `/srv/aimee`. The path does not belong in the source code, because it is different on every computer, and programs that run without a person at the keyboard usually get such settings from their environment.

An **environment variable** is a name with a text that a process receives when it starts. Write it in front of the command:

```console {os="Linux, macOS"}
$ AIMEE_NOTES=/srv/aimee bin/aimeed
Watching /srv/aimee: 1 notes
```

**Windows:** In PowerShell, these are two lines: `$env:AIMEE_NOTES = "collection"`, then `bin\aimeed.exe`. The variable stays set until you close the window.

In Go, `os.Getenv` reads it. Python has `os.environ`, and Rust `std::env::var`. A small function adds what should hold without the variable:

```go {file=cmd/aimeed/main.go}
// setting returns an environment variable, or fallback if it is not set.
func setting(name, fallback string) string {
	if value := os.Getenv(name); value != "" {
		return value
	}
	return fallback
}
```

`main` uses it for two settings, `AIMEE_NOTES` and `AIMEE_INTERVAL`, the pause between two looks. The text comes from outside, so it is checked at once. Stop `aimeed` and try a value without a unit:

```console {os="Linux, macOS"}
$ AIMEE_INTERVAL=2 bin/aimeed
AIMEE_INTERVAL needs a time such as 2s or 1m
```

A process passes a *copy* of its environment to every process that it starts [9]. `export` puts a variable into the environment of your terminal, so that all later commands get it. What a child changes stays with the child. Predict the two lines that this prints:

```console {os="Linux, macOS"}
$ export AIMEE_NOTES=collection
$ bash -c 'AIMEE_NOTES=elsewhere; echo $AIMEE_NOTES'
elsewhere
$ echo $AIMEE_NOTES
collection
$ unset AIMEE_NOTES
```

You have used an environment variable since chapter @first-program without seeing it. `PATH` holds a list of folders, and when you type `python3`, they are searched from left to right for a file of that name. "Command not found" means that it was in none of them. The folder you are in is usually not on the list, hence the `./` in front of your own programs.

> **Careful:** An environment variable is not a safe. Every process that a service starts gets a copy, and the manual of systemd advises against passing passwords this way [10]. An option on the command line is worse, because `ps` shows it to all users. A file that only the service may read is better.

## The command line: small tools, combined

The program that reads your commands is called a **shell**. It is an ordinary process. On Ubuntu it is `bash`, on macOS `zsh`, on Windows PowerShell. It starts each command as a child process and, before that, can connect their inputs and outputs.

`bin/split` from chapter @source-to-machine reads text and writes one word per line. It does nothing else. Aimee itself uses the library from chapter @faster, but a library has no standard input, so the small program was worth keeping. With four tools that are decades old, it counts the most frequent words of the collection:

```console {os="Linux, macOS"}
$ cat collection/*.txt collection/*.md | bin/split | sort | uniq -c | sort -rn | head -n 3
     99 the
     25 in
     14 is
```

The `|` is a **pipe**: what the process on the left writes to its standard output, the process on the right reads from its standard input. Read the line from left to right:

| Command | What it does |
|---|---|
| `cat FILE...` | writes the files one after the other. The shell replaces `*.txt` by all matching names |
| `bin/split` | one word per line |
| `sort` | equal lines come together |
| `uniq -c` | makes one of equal neighbors and counts them |
| `sort -rn` | by number, the largest first |
| `head -n 3` | keeps the first three |

Aimee's own command `words` gives the same numbers. Compare with `python3 aimee.py --notes collection words`. Two ways that do not share their code and agree are a good proof for both.

All six processes run at the same time. The kernel keeps a small buffer in each pipe. If it is full, the writer waits, and if it is empty, the reader does. This is why a pipe can handle a file that is larger than the memory.

In 1978, Doug McIlroy of Bell Laboratories, who had insisted on pipes until Unix got them in 1972 [11], wrote down with two colleagues what had grown out of them. "Make each program do one thing well" is the first rule. The second is to expect that the output of a program becomes the input of another one that nobody has thought of yet [12]. `bin/split` keeps both, without having been planned that way.

Combining also explains strange programs. Which system calls does `title.py` make most often?

```console {os=Linux}
$ strace -f python3 title.py locked.txt 2>&1 | grep -o '^[a-z0-9_]*(' | sort | uniq -c | sort -rn | head -n 3
     66 rt_sigaction(
     60 newfstatat(
     31 openat(
```

31 calls to open something, and one line of output. Most of them are for Python's own modules. (`grep -o` prints only the part that matches the pattern.)

Three more signs send the output elsewhere:

| Sign | Meaning |
|---|---|
| `< FILE` | standard input comes from the file |
| `> FILE`, `>> FILE` | standard output goes to the file. `>` empties it first, `>>` appends |
| `2> FILE` | the error messages go to the file |

Because error messages have their own way, they do not get mixed into the data. There is a trap, though:

```console {os="Linux, macOS"}
$ cat nope.txt | wc -l
cat: nope.txt: No such file or directory
0
$ echo $?
0
```

`wc -l` counts lines, and `$?` is the exit code of the last command. `cat` failed, but the exit code of a pipe is that of its last process, and `wc` was happy with nothing. In a script, put `set -o pipefail` at the top, and in `bash` and `zsh` the whole line then counts as failed.

**Windows:** PowerShell also has `|`, but it passes objects with named fields instead of text. The idea of combining is the same, the tools are different.

> **Tip:** If you need something once, combine tools. If the line grows longer than the screen, or somebody else will use it, write a program with a test.

## Services: programs that stay

`aimeed` runs as long as your terminal is open. A **service** is a program that runs without a terminal: the system starts it together with the computer, notes its output and starts it again after a failure. On most Linux systems, *systemd* does this work. It is the process with the number 1.

For the service, we make a user of its own, `aimee`. If it ran as you, it could do everything that you can: read your mail, change your programs. If it ran as root, it could do that for everybody.

```console {os=Linux}
$ sudo useradd --system --shell /usr/sbin/nologin aimee
$ sudo chgrp aimee /srv/aimee
$ chmod 750 /srv/aimee
$ ls -ld /srv/aimee
drwxr-x--- 2 you aimee 4096 ... /srv/aimee
```

![The line drwxr-x--- taken apart: d for folder, rwx for the owner you, r-x for the group aimee, three dashes for all others. Below each part its number: 7, 5 and 0.](../images/folder-rights.svg)
*Figure: Each user finds exactly one of the three groups. The service is in the middle one, Wim is on the right.*

`--system` makes an account for a program, and `nologin` means that nobody can log in with it. `chgrp` gives the folder to the group `aimee`. Now all three parts of the rights have work to do.

> **Careful:** Your note about Wim still has `600` from before. The service can see that it exists and cannot read it. That is enough for watching. When Aimee reads the notes later, it will need `640` and the group `aimee`.

systemd learns from a small file what it should run. The file `deploy/aimeed.service` is declarative in the sense of chapter @declarative: it describes a state, and systemd takes care that it holds.

```ini {file=deploy/aimeed.service}
[Service]
ExecStart=/usr/local/bin/aimeed
Environment=AIMEE_NOTES=/srv/aimee
User=aimee
Restart=on-failure
```

These are the lines that matter. Above them stands a description, below them that the service belongs to the normal start of the computer. Install the program and the file, then start the service:

```console {os=Linux}
$ sudo install bin/aimeed /usr/local/bin/
$ sudo cp deploy/aimeed.service /etc/systemd/system/
$ sudo systemctl daemon-reload
$ sudo systemctl start aimeed
$ ps -C aimeed -o pid,ppid,user,args
    PID    PPID USER     COMMAND
    840       1 aimee    /usr/local/bin/aimeed
```

`install` copies the file and gives it to root, so that the service cannot change its own program. `daemon-reload` makes systemd read its files again. The parent is now process 1, and the user is `aimee`.

`aimeed` still writes to standard output, but there is no terminal. systemd collects the lines in its journal, and `journalctl` shows them. Add a note and look:

```console {os=Linux}
$ python3 aimee.py --notes /srv/aimee add 2026-09-11 Buy sixty candles.
Noted in 2026-09-11-buy-sixty-candles.txt
Notes so far: 2
$ sudo journalctl -t aimeed -o cat
Watching /srv/aimee: 1 notes
new: 2026-09-11-buy-sixty-candles.txt
```

`-t aimeed` picks the lines of this program, and without `-o cat` each one also gets a time. You never see half a note here, by the way, because `save` from chapter @files-and-errors writes it elsewhere and renames it in one step.

What does `Restart=on-failure` do? Predict it, then remove the process in the hard way:

```console {os=Linux}
$ sudo pkill -9 aimeed
$ ps -C aimeed -o pid,ppid,user,args
    PID    PPID USER     COMMAND
    861       1 aimee    /usr/local/bin/aimeed
```

It has a new number, so this is a new process of the same program. systemd noticed the death of its child and started another one. The new one begins with an empty memory: what happened to the notes in between, it does not know. If it fails again and again within a short time, systemd gives up, and `systemctl status aimeed` shows `failed`.

Finally, `sudo systemctl enable aimeed` makes it start with the computer, `stop` sends the `SIGTERM` that you know, and `disable` takes back the `enable`.

**macOS:** The process with the number 1 is `launchd`. It reads descriptions of services from `/Library/LaunchDaemons`, calls "always running" `KeepAlive`, and also sends `SIGTERM` when it wants a service to stop [13].

**Windows:** The system has services as well, but a program must be written for that and answer the service manager. `aimeed` is not. In the current Ubuntu for WSL, systemd is running [14], so this section works there.

### Least privilege

We gave the service its own user, one folder and no right to write there. That follows a rule which Jerome Saltzer and Michael Schroeder wrote down in 1975: "Every program and every user of the system should operate using the least set of privileges necessary to complete the job" [15]. It is called **least privilege**. It prevents no mistake in the program. It limits what a mistake, or somebody who exploits it, can reach.

The price is work. You have to find out what the program needs, and each new feature may need something more. When you do that for the first time, something will not start, and the message is then usually "Permission denied". Give back the one right that is missing.

The same rule helps with a program that an AI has written for you. `sudo -u aimee python3 - < program.py` runs it with the rights of a user who owns nothing. (Your own shell opens the file here, because `aimee` cannot look into your home folder.) It can still use the network and read whatever is open to everybody, so it is a fence and no wall.

How to reduce the points of attack of a whole computer is shown in the chapter ["Hardening Servers"](https://github.com/rbe/security-book/blob/main/chapters/hardening-servers/content/hardening-servers.md) of the Security Book. The chapter ["Confining Services and Containers"](https://github.com/rbe/security-book/blob/main/chapters/confining-services/content/confining-services.md) does with a web server what you now do with Aimee.

## Exercise: take away what the service does not need

You need the service from [the last section](#services-programs-that-stay), running, and the user `wim`.

### Part A: what does it need? (15 minutes)

Write down your prediction first: does `aimeed` open the notes? Does it write anywhere? Does it use the network? Does it start other programs? Then record a few seconds and stop with Ctrl and C:

```console {os=Linux}
$ AIMEE_NOTES=collection strace -f -o trace.txt bin/aimeed
```

Search `trace.txt` with `grep` for `openat`, `socket(`, `execve` and the name of a note. Then write one sentence that says which rights the service needs, and compare it with the rights it has.

### Part B: somebody else's file (15 minutes)

Wim keeps a diary and is careless with the rights of the home folder:

```console {os=Linux}
$ echo "They think I do not know about the cake." | sudo -u wim tee /home/wim/diary.txt
$ sudo chmod 755 /home/wim
```

`tee` writes its input to a file and also to the screen. Now send the service there. A folder `aimeed.service.d` can hold additions to the service file:

```console {os=Linux}
$ sudo mkdir /etc/systemd/system/aimeed.service.d
$ printf '[Service]\nEnvironment=AIMEE_NOTES=/home/wim\n' > elsewhere.conf
$ sudo cp elsewhere.conf /etc/systemd/system/aimeed.service.d/
$ sudo systemctl daemon-reload
$ sudo systemctl restart aimeed
```

What does the journal say, and why did the own user not prevent it?

### Part C: put up the fence (20 minutes)

`deploy/fence.conf` takes away the rest. Look up two of the lines in the manual, with `man systemd.exec` or on the web [10]:

```ini {file=deploy/fence.conf}
NoNewPrivileges=yes
CapabilityBoundingSet=
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
PrivateDevices=yes
PrivateNetwork=yes
SystemCallFilter=@system-service
SystemCallArchitectures=native
```

1. Copy it into the folder from part B, reload and restart. What does the journal say now?
2. Move `elsewhere.conf` out of the folder, reload, run `sudo systemctl reset-failed aimeed`, and restart. Prove that the service still works.
3. Compare `sudo systemd-analyze security aimeed` with and without the fence.

### Part D: on your own (15 minutes)

`systemd-analyze` lists what is still open. Take away three more things, *one at a time*, and check after each one that a new note is still noticed. One right that the fence takes away must come back in chapter @networking. Which one? There is no solution for this part.

<details>
<summary>Hints for the solution</summary>

**Part A.** The `openat` lines name a few files with facts about the system, and then the folder again and again. All are opened with `O_RDONLY`. No note is opened. Their names appear only in `newfstatat`, the question about size and time. There is no `socket(` and only one `execve`, the start of `aimeed` itself. So it needs to list one folder and pass through it, and nothing else. It has much more: the network, `/tmp`, and every file that is open to everybody.

**Part B.** The journal says `Watching /home/wim: 1 notes`. The kernel looked at the third group of rights, and Wim had opened it to all others. An own user protects only what others have closed.

**Part C.** Now it says `open /home/wim: permission denied`, several times, because systemd tries again and then gives up. `ProtectHome=yes` hides all home folders from the service, whatever their rights are. What the lines do, in short:

| Line | Takes away |
|---|---|
| `NoNewPrivileges` | gaining more rights later, for example through `sudo` |
| `CapabilityBoundingSet=` | all pieces of root's power, since the list is empty |
| `ProtectSystem=strict` | writing, almost everywhere |
| `ProtectHome`, `PrivateTmp`, `PrivateDevices` | home folders, the shared `/tmp`, the hardware |
| `PrivateNetwork` | the network |
| `SystemCallFilter` | system calls that a normal service does not need |
| `SystemCallArchitectures` | calls in the form of another kind of processor |

With our systemd 259, the value fell from 9.2 to 3.5, and smaller is better. It only counts which switches are set. It does not know whether your service works or whether the fence holds. You have just tested both.

</details>

### How to check your solution

- The service works: after you add a note to `/srv/aimee`, `sudo journalctl -t aimeed -o cat` ends with `new:` and its name.
- The fence holds: with `elsewhere.conf`, the last line is `open /home/wim: permission denied`.
- Counter-check: without `fence.conf` but with `elsewhere.conf`, it is `Watching /home/wim: 1 notes`. If you never saw this line, you do not know whether it was the fence that stopped the service or something else.
- At the end, `sudo -u wim ls /srv/aimee` is refused.

To clean up, run `sudo systemctl disable --now aimeed`. Then delete the files that you copied, the folder `/srv/aimee`, and the two users with `sudo userdel -r wim` and `sudo userdel aimee`. If you want to go on with Aimee as a service, keep everything but Wim.

## Summary

- The kernel stands between programs and hardware. A program asks it through system calls, and it decides by user, whatever language the program is written in.
- A process is a running program with its own virtual memory, open files, environment and user. A signal asks it to stop, and `SIGKILL` does not ask.
- Rights stand on files and folders for owner, group and all others. Whoever may write in a folder may delete in it.
- Environment variables are copied from parent to child at the start. They are good for settings and bad for secrets.
- Pipes connect small programs that run at the same time. Look at the exit code of every part.
- A service runs without a terminal, under a user of its own, with the least privilege that is enough.

The cake was a success. Wim acted surprised, and did it well. The sixty candles on it were from Wim, who had bought them on Thursday, to be on the safe side.

### Review questions

1. You start `bin/aimeed` in two terminals. How many programs and how many processes are there, and what do they share?
2. A file has the rights `rw-------`, and yet another user has deleted it. How is that possible?
3. An AI gives you a program and writes in a comment that it does not touch any file outside its folder. How do you check that?
4. You set `AIMEE_NOTES` in one terminal with `export`. In another one, `aimeed` still watches `notes`. Why?
5. Why does the service not run as your own user, although that would be easier?

<details>
<summary>Answers</summary>

1. One program and two processes. They share the file with the machine code, but not their memory, and each has its own number.
2. Deleting changes the folder. The other user, or everybody, has the right to write there.
3. Run it under `strace -f`, as a user with few rights, and look at the `openat` lines. That shows what it did this time, with this input. The rights hold every time.
4. Only processes started from the first terminal get the copy. The second terminal is not a child of the first.
5. A mistake in the service, or somebody who exploits it, could then do everything that you can do.

</details>

### New terms

kernel, process, virtual memory, file descriptor, signal, system call, file permissions, environment variable, shell, pipe, service, least privilege. Short explanations are in the glossary (chapter @glossary).

### What comes next

While `aimeed` waits for two seconds, the processor could have read all your notes. Soon Aimee will read many documents, and one after the other takes time. Chapter @concurrency lets several workers loose on the same index. The first thing they produce is an entry that vanishes, on some runs and never while you are looking.

## Sources {-}

1. Linux man-pages, inotify(7), <https://man7.org/linux/man-pages/man7/inotify.7.html>
2. Linux man-pages, signal(7), <https://man7.org/linux/man-pages/man7/signal.7.html>
3. Dennis M. Ritchie: "The Development of the C Language", 1993, <https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html>
4. IEEE Spectrum: "Linux at 25: Why It Flourished While Others Fizzled", 2016, <https://spectrum.ieee.org/linux-at-25-why-it-flourished-while-others-fizzled>
5. strace, manual page strace(1), <https://man7.org/linux/man-pages/man1/strace.1.html>
6. Microsoft, Sysinternals, "Process Monitor", <https://learn.microsoft.com/sysinternals/downloads/procmon>
7. Linux man-pages, path_resolution(7), section "Permissions", <https://man7.org/linux/man-pages/man7/path_resolution.7.html>
8. Microsoft, Windows commands, "icacls", <https://learn.microsoft.com/windows-server/administration/windows-commands/icacls>
9. Linux man-pages, environ(7), <https://man7.org/linux/man-pages/man7/environ.7.html>
10. systemd, manual page systemd.exec(5), <https://man7.org/linux/man-pages/man5/systemd.exec.5.html>
11. Dennis M. Ritchie: "The Evolution of the Unix Time-sharing System", section "Pipes", <https://cseweb.ucsd.edu/~ricko/CSE80/Evolution_Unix_hist.html>
12. M. D. McIlroy, E. N. Pinson, B. A. Tague: "UNIX Time-Sharing System: Foreword", The Bell System Technical Journal, July-August 1978, <https://ia902701.us.archive.org/12/items/bstj57-6-1899/bstj57-6-1899_text.pdf>
13. Apple, Documentation Archive, "Creating Launch Daemons and Agents", <https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatinglaunchdJobs.html>
14. Microsoft, "Use systemd to manage Linux services with WSL", <https://learn.microsoft.com/windows/wsl/systemd>
15. Jerome H. Saltzer, Michael D. Schroeder: "The Protection of Information in Computer Systems", 1975, <https://web.mit.edu/Saltzer/www/publications/protection/Basic.html>

Wim, the computer in the hall and the notes in `/srv/aimee` are invented.
