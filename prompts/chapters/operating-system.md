# The operating system: processes, files, rights

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can watch a running program and explain which files, rights and processes it uses.
- **Prerequisites:** chapters @source-to-machine and @faster, with your folder `aimee`, its `Makefile` and `collection`. You need Go, Rust with Cargo and Python. [The section on system calls](#system-calls-asking-the-kernel) installs `strace`.
- **Why it matters:** Alone: nobody else looks when your service stops at night. With AI: rights decide what a generated program is able to do, whatever it contains.
- **Languages:** Go leads with `aimeed`. Python, Go and Rust open the same file, so that the common system call shows. Small tools of the command line.
- **Aimee:** before: the state of @faster, with programs that finish at once. After: `cmd/aimeed` with the package `watch` prints new, changed and deleted notes and stops cleanly at `SIGINT` and `SIGTERM`. Settings `AIMEE_NOTES` and `AIMEE_INTERVAL`. `deploy/` holds the service for systemd and its fence. `make` builds `bin/aimeed` too, beside `bin/aimee-query`, `bin/split` and `bin/splitter.so`. The reader copies this state on a branch, as @source-to-machine shows.
- **People:** Ken Thompson and Dennis Ritchie, Linus Torvalds.
- **Security Book:** `hardening-servers`: attack surface and least privilege; `confining-services`: a service gets only what it needs. Both in the section on services.
- **Box "Tested with":** everything ran on Ubuntu 26.04 LTS, the service under systemd 259 in a container. Services and rights on macOS and Windows come from the manuals. On 1 January 2027, the tests also passed on macOS, on Windows and in Ubuntu under WSL.

## Opening scene
A shared computer in the hall. Wim from upstairs reads the note about the surprise for Wim's own birthday, and nobody broke in. The summary returns to the cake.

## Outline and content
- Who is allowed to read this? What the operating system decides
  The scene on the reader's own machine, with a second user. The kernel is asked and decides.
- Programs and processes
  - A program that looks again and again
  - Program and process
  - Ending a process
  The package `watch` in two pieces. Polling, and what inotify does. `ps`, `/proc`, own memory for each process: virtual memory in three sentences. `SIGTERM` against `SIGKILL`, `signal.NotifyContext`.
- System calls: asking the kernel
  - Three languages, one question
  `title` in Python, Go and Rust meets a file without rights: three messages, one `openat`, one `EACCES`. The number that comes back is the file descriptor. Counter-check with the right to read.
- Files and permissions
  - Rights on a folder mean something else
  Owner, group, others. Proof that deleting needs a right on the folder. Why `chmod 777` is no cure. root. macOS and Windows.
- Environment variables and settings
  Copied from parent to child. `export`, `PATH`. No secrets there.
- The command line: small tools, combined
  Pipe, redirection, exit code of a pipe. `bin/split` in a chain gives the same numbers as Aimee's `words`, and is the reason why the program stays beside the library. McIlroy.
- Services: programs that stay
  - Least privilege
  A user of its own, the service file, the journal, restart after a hard end. launchd and Windows services. Saltzer and Schroeder.
- Exercise: take away what the service does not need
  See below.

## Figures
- `system-call.svg`: three programs above the border, the kernel with its check below. Caption: "The rights are checked below the line. No program gets past it, whatever language it is written in."
- `folder-rights.svg`: the line `drwxr-x---` taken apart. Caption: "Each user finds exactly one of the three groups. The service is in the middle one, Wim is on the right."

## Exercise
- Part A: predict and then record what `aimeed` needs (15 minutes)
- Part B: send the service to somebody else's folder, and see that an own user is not enough (15 minutes)
- Part C: put up the fence, prove that it holds and that the service still works (20 minutes)
- Part D: take away three more rights, alone (15 minutes)

## Take care
- A home folder on Ubuntu is closed to others by default (750), so the scene needs a folder outside.
- The watcher needs `r` and `x` on the folder and no right on the notes. The next chapters read them and need more.
- `aimeed` stops with an error if the folder cannot be read. Otherwise a folder that is away for a moment would look like many deleted notes.
- `cat` on Ubuntu 26.04 copies with `splice`, so `strace cat` shows no `read` of the file. Use `title`.
- `clock_gettime` is usually no system call on Linux. Do not name the time as an example.
- `PrivateNetwork=yes` must go in the chapter on networking.

## New terms
kernel (Betriebssystemkern), process (Prozess), virtual memory (Virtueller Speicher), file descriptor (Dateideskriptor), signal (Signal), system call (Systemaufruf), file permissions (Dateirechte), environment variable (Umgebungsvariable), shell (Shell), pipe (Pipe), service (Dienst), least privilege (Minimale Rechte)

## Sources
- Linux man-pages, inotify(7), <https://man7.org/linux/man-pages/man7/inotify.7.html>
- Linux man-pages, signal(7), <https://man7.org/linux/man-pages/man7/signal.7.html>
- Dennis M. Ritchie: "The Development of the C Language", 1993, <https://www.nokia.com/bell-labs/about/dennis-m-ritchie/chist.html>
- IEEE Spectrum: "Linux at 25: Why It Flourished While Others Fizzled", 2016, <https://spectrum.ieee.org/linux-at-25-why-it-flourished-while-others-fizzled>
- strace, manual page strace(1), <https://man7.org/linux/man-pages/man1/strace.1.html>
- Microsoft, Sysinternals, "Process Monitor", <https://learn.microsoft.com/sysinternals/downloads/procmon>
- Linux man-pages, path_resolution(7), section "Permissions", <https://man7.org/linux/man-pages/man7/path_resolution.7.html>
- Microsoft, Windows commands, "icacls", <https://learn.microsoft.com/windows-server/administration/windows-commands/icacls>
- Linux man-pages, environ(7), <https://man7.org/linux/man-pages/man7/environ.7.html>
- systemd, manual page systemd.exec(5), <https://man7.org/linux/man-pages/man5/systemd.exec.5.html>
- Dennis M. Ritchie: "The Evolution of the Unix Time-sharing System", section "Pipes", <https://cseweb.ucsd.edu/~ricko/CSE80/Evolution_Unix_hist.html>
- M. D. McIlroy, E. N. Pinson, B. A. Tague: "UNIX Time-Sharing System: Foreword", The Bell System Technical Journal, July-August 1978, <https://ia902701.us.archive.org/12/items/bstj57-6-1899/bstj57-6-1899_text.pdf>
- Apple, Documentation Archive, "Creating Launch Daemons and Agents", <https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatinglaunchdJobs.html>
- Microsoft, "Use systemd to manage Linux services with WSL", <https://learn.microsoft.com/windows/wsl/systemd>
- Jerome H. Saltzer, Michael D. Schroeder: "The Protection of Information in Computer Systems", 1975, <https://web.mit.edu/Saltzer/www/publications/protection/Basic.html>
