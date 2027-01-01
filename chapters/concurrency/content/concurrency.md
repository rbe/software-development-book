# Concurrency: several things at once

**Learning goal:** After this chapter you can cause a race between two activities, explain it and fix it.

**Prerequisites:** chapter @operating-system, with the state of `aimee` that it leaves: `aimeed`, its folder `watch` and the splitter as a library. You need Go, Rust with Cargo, Python and a C compiler. Elixir is needed for one short example only, which you can also just read.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Go 1.26.8, Rust 1.93.1, Python 3.14.4, gcc 15.2.0 and Elixir 1.18.3, on a machine with four CPUs that also had other work to do. On 1 January 2027, the programs also passed their tests on macOS and Windows, the programs in C on Windows only under WSL. Nobody has followed the steps there by hand. State: December 2026.

## The entry that vanished: a first race condition

Open day at the fire station. The children may ride along in the fire engine once, and for that they need a place on the list. The list is a file on a shared drive. Greta opens it at the north door, Yusuf at the south door.

At five past two, Greta opens the file. A minute later, Yusuf opens it too. Greta adds Matteo and saves. Yusuf adds a girl named Ida and saves. At three o'clock, Matteo stands in front of the fire engine, with a helmet on, and is not on the list.

Greta remembers typing the name. Yusuf has deleted nothing. Both are right. Yusuf's list was a copy from before Matteo, and when it was saved, it replaced the newer one.

Here is the smallest version of the two doors. The list has shrunk to a number, and each door adds a million children to it. Make a folder `race` beside `aimee` and save this there as `rides.go`:

```go {file=rides.go}
func main() {
	rides := 0
	door := func() {
		for range 1_000_000 {
			rides = rides + 1
		}
	}
	var doors sync.WaitGroup
	doors.Go(door)
	doors.Go(door)
	doors.Wait()
	fmt.Println(rides, "of 2000000")
}
```

Above it stand `package main` and the imports `fmt` and `sync`. `doors.Go(door)` starts the function and does not wait for its end, so the second call starts while the first may still be running. `doors.Wait()` waits for both. Write down which number you expect, then run it several times:

```console {os=all}
$ go run rides.go
1376435 of 2000000
$ go run rides.go
2000000 of 2000000
$ go run rides.go
2000000 of 2000000
$ go run rides.go
1211166 of 2000000
```

Your numbers will differ, and ours differ from run to run. The program has no random numbers in it and gets no input. And yet it counts correctly only now and then.

`rides = rides + 1` looks like one step. For the computer there are three: read the number, add one, write the result. If the other door reads between your reading and your writing, both have read the same number, and both write the same result:

![Two timelines. Without a lock, north reads 41, south reads 41, north writes 42 and south writes 42. The number is 42 after two children. With a lock, north reads 41 and writes 42 while south waits. Then south reads 42 and writes 43.](../images/race.svg)
*Figure: Above and below, the same four steps are carried out. Only their order differs, and one child is missing.*

This is a **race condition**: the result depends on which of several activities is faster. No single line of the program is wrong.

What happens with a smaller number? With 1,000 children at each door, the program gave the right answer in 196 of 200 runs. A test would have been green. The first door is usually finished before the second one has started.

Such a fault comes rarely, and it is gone when you look. Neither reading the program nor a simple test will show you the race, and when an AI wrote it, nobody has even wondered about the order. So you need to know where races come from, and you need a tool that finds them. In a machine for treating cancer, the Therac-25, a race condition killed patients. Chapter @operations tells how.

## Concurrency and parallelism

The two words are often mixed up. **Concurrency** means that several activities are under way in the same period of time and may take turns. **Parallelism** means that several activities are carried out at the same instant. The Go blog puts it like this: "Concurrency is about dealing with lots of things at once. Parallelism is about doing lots of things at once" [1].

Think of the kitchen at the fire station. One cook with three pots stirs one, salts the next and waits for the third to boil. That is concurrent, with a single pair of hands. Three cooks are parallel.

A program is concurrent because it was written that way. It becomes parallel when the machine has several processor cores to run it on. You can take the parallelism away and keep the rest. `GOMAXPROCS` says how many cores Go may use for your code at the same time:

```console {os="Linux, macOS"}
$ GOMAXPROCS=1 go run rides.go
2000000 of 2000000
```

Correct, but do not rely on it. With one core, the doors still take turns, and a change of turn between reading and writing would lose a child as before. It is just much rarer.

| | One at a time | Several at once |
|---|---|---|
| The work is computing | takes as long as it takes | faster with parallelism, up to the number of cores |
| The work is waiting for a disk, a network or a person | mostly idle | faster with concurrency, even on one core |

Aimee needs both. While `aimeed` waits for new notes, it should answer questions. And when it starts, it should read many notes at the same time.

## Threads, shared memory and locks

A process has its own memory, as you saw in chapter @operating-system. Inside it, several activities can run, and each of them is a **thread**: it has its own call stack and its own place in the program, and the kernel gives it time on a core. All threads of a process use the same variables. That is **shared memory**, and it is fast and dangerous for the same reason: nothing has to be copied, and nobody is asked.

There are usually far more threads than cores. The part of the kernel that decides which one runs next, and on which core, is the **scheduler** [2]. It may stop a thread at any moment to let another one go on. That change is a **context switch**: the registers of the first thread are put away in memory, and those of the second are fetched. So a program cannot know when it will be interrupted. It can happen between Greta's reading and Greta's writing. Each switch also costs a little time in which nothing of yours is computed, so a thousand busy threads on four cores are no gain.

### The same doors in C

In C you start threads with the library `pthread`. This program and all others of the chapter are in the folder `concurrency` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). Copy those that begin with `rides`, and `deadlock.go` and `waiting.py`, into `race`. `rides.c` is **faulty on purpose**:

```c {file=rides.c}
int rides = 0;

void *door(void *unused) {
    for (int i = 0; i < 1000000; i++)
        rides = rides + 1;
    return NULL;
}
```

`main` starts two threads with `pthread_create` and waits for them with `pthread_join`. Translate it twice. `-O1` and `-O2` tell the compiler how hard it should try to make the program fast:

```console {os="Linux, macOS"}
$ cc -O1 -o rides-c rides.c
$ ./rides-c
1000000 of 2000000
$ cc -O2 -o rides-c rides.c
$ ./rides-c
2000000 of 2000000
```

With gcc on our machine, these two numbers came out in every run. With `-O1`, each thread keeps the number in a register while it counts and writes it back only at the end, so one door disappears completely. With `-O2`, the compiler replaces the loop by a single addition of one million. The gap between reading and writing is then tiny, and the program looks repaired. It is not.

The compiler may do both. When two threads use the same place in memory at the same time, at least one of them writes, and nothing puts the accesses in order, that is a **data race**. In C, a data race is undefined behavior [3], like the pointers that ran wild in chapter @memory: anything may happen, and it may change with the next version of the compiler. Go is milder, but there too a race on a map or a slice can damage memory [4].

### The race detector

Go has a tool that watches every access to memory while the program runs. The option is `-race`. On Linux it needs a C compiler, which you have [5]:

```console {os=all}
$ go run -race rides.go
==================
WARNING: DATA RACE
Read at 0x00c0000180e8 by goroutine 8:
  main.main.func1()
      /home/you/race/rides.go:13 +0x37

Previous write at 0x00c0000180e8 by goroutine 9:
  main.main.func1()
      /home/you/race/rides.go:13 +0x49
...
exit status 66
```

(A *goroutine* is Go's light kind of thread, here one for each door. [Its section](#goroutines-and-channels-passing-messages) comes below.) The detector names the line, and it does so even in a run in which the number comes out right, because it looks at the accesses and not at the result. It has limits. It sees only what really runs, and the program becomes 2 to 20 times slower [5]. So use it in tests. For C, `cc -fsanitize=thread` does the same work.

### One pen

The fire station could solve its problem with a single pen: whoever wants to write needs the pen, and there is only one. In a program, this is a **lock**, also called a *mutex*, from "mutual exclusion". One activity takes it, and all others that want it wait until it is given back:

```go {file=rides_lock.go}
	var pen sync.Mutex
	door := func() {
		for range 1_000_000 {
			pen.Lock()
			rides = rides + 1
			pen.Unlock()
		}
	}
```

The rest stays the same. `go run rides_lock.go` prints `2000000 of 2000000`, and `go run -race rides_lock.go` has nothing to report. That is the proof. The counter-check is the program from before.

Look at what the lock does not do. It knows nothing about `rides`. That the pen belongs to the number is an agreement, and any other line may change `rides` without asking.

The pen has a history. In the 1960s, Edsger Dijkstra described the *semaphore*: a number that several processes share. Whoever wants to go on lowers it by one and has to wait if it is zero. Whoever is done raises it again. Both steps cannot be divided, and that is the whole trick [6]. With the number 1 it is our pen, and with 4 it lets four in at a time. You will use that at the end of the chapter. Per Brinch Hansen and Tony Hoare went one step further and tied the lock to the data that it protects. In a *monitor*, the data can only be reached through functions that take the lock by themselves [7]. That closes the gap of the last paragraph, and Rust's `Mutex` follows the same thought.

### Two clicks at the same time

A lock around each access is still not enough. Suppose there is one seat left, and two parents click on "Book" at the same moment. For each of them, the program asks "is a seat free?", hears yes, and books it. Even if every question and every booking takes the lock, the seat is sold twice, because the answer was out of date before it was used. What belongs together is the question *and* the booking, so both must happen under one lock.

This gap between checking and acting is also a security problem. The chapter ["Web Applications and OWASP"](https://github.com/rbe/security-book/blob/main/chapters/owasp/content/owasp.md) of the Security Book puts two clicks at the same time on its list of questions under "insecure design": how would I abuse this? A voucher that can be redeemed twice needs no attacker with special tools, only two browser windows.

> **Remember:** A data race is about single accesses to memory, and a tool can find it. A race condition is about the meaning of several steps. A program without any data race can still sell one seat twice.

### An index for several workers

Now to Aimee. Until now, every search has read all notes again. `aimeed` keeps running, so it can keep the index in memory. The new package `index` is the inverted index from chapter @data-structures, in Go, with a lock:

```go {file=index/index.go}
type Index struct {
	lock  sync.RWMutex // protects both maps
	notes map[string]query.Note
	names map[string][]string // for each word, the names of its notes
}
```

The lock stands in the same struct as the data it protects, and the fields begin with small letters, so no other package can get at them. A `sync.RWMutex` is a lock that can be taken in two ways: any number of readers may have it at the same time with `RLock`, but a writer has it alone with `Lock`. Searches do not disturb each other then.

```go {file=index/index.go}
func (x *Index) Put(name, text string) {
	note := query.NewNote(query.DateOf(name), text) // takes longest, needs no lock

	x.lock.Lock()
	defer x.lock.Unlock()
	x.remove(name)
	x.notes[name] = note
	for word := range note.Words {
		x.names[word] = append(x.names[word], name)
	}
}
```

Splitting the text into words happens before the lock, because it touches nothing that is shared. The shorter a lock is held, the less the others wait. `defer` gives it back at the end, whatever happens in between.

Removing the old version and adding the new one happen under the same lock. No search can see the moment in which the note is missing. (`query.DateOf` is an old friend: it was `dateOf` in `aimee-query`, and has moved to the package `query` because two programs need it now.)

`Search(node)` takes a tree from `query.Parse`, holds the lock for reading, and returns a new, sorted list of names. It never hands out a piece of the index itself. Otherwise the caller could read it after the lock is gone.

### The simplest protection: change nothing

A `query.Note` with its set of words is never changed after `NewNote` has made it. When a file changes, `Put` makes a new one. So as many goroutines as you like may read it, without any lock. A race needs somebody who writes, and data that is immutable, in the sense of chapter @styles, has no such person. The printed program of the open day hangs on both doors, and nobody has to queue for it.

Ask yourself in this order: Must these activities share anything? If so, must it change? Only if the answer is yes twice do you need a lock or one of the ways below.

## Deadlock

Greta has the list and needs the pen. Yusuf has the pen and needs the list. Both are polite and wait until the other one is done. This is a **deadlock**: each waits for something that only the other can give up, so nothing ever happens again.

```go {file=deadlock.go}
	helpers.Go(func() { // Greta
		list.Lock()
		defer list.Unlock()
		ready <- true
		pen.Lock()
		defer pen.Unlock()
		fmt.Println("Greta writes")
	})
```

Yusuf's part is the mirror image: first `pen`, then `<-ready`, then `list`. `list` and `pen` are two locks. The `ready` in the middle makes sure that both have their first lock before either asks for the second. Without it, the program would run through on most days. Predict, then run:

```console {os=all}
$ go run deadlock.go
fatal error: all goroutines are asleep - deadlock!

goroutine 1 [sync.WaitGroup.Wait]:
...
goroutine 7 [sync.Mutex.Lock]:
...
	/home/you/race/deadlock.go:18 +0xb8
...
goroutine 8 [sync.Mutex.Lock]:
...
	/home/you/race/deadlock.go:26 +0xb3
```

Go notices when *everybody* is waiting, and shows where. Do not count on that in a service. There, some part is nearly always awake, for example the loop that looks for new notes, and then two others can hang forever without a word. With `-race`, this very program also hangs silently on our machine. Stop it with Ctrl and C.

A deadlock with two locks needs opposite orders. So the cure is a rule: everybody takes the locks in the same order, first the list, then the pen. Change Yusuf's part, remove the two lines with `ready`, and both can write. A better cure is to need only one lock at a time. `Index` has a single lock, and while it holds it, it asks for no other.

## Goroutines and channels: passing messages

What `doors.Go` started was a **goroutine**: a function that runs concurrently with others, managed by the runtime of Go and not by the kernel. Go has a scheduler of its own, which spreads the goroutines over a few threads. When one goroutine has to wait, its place goes to the next. A new one gets only a few kilobytes of memory, so a program can have hundreds of thousands of them [8]. The bare form is `go`, in front of a call: `go door()`.

The fire station has another way out, without a pen. The doors do not write at all. They call the names to one person who sits at the only list. This is **message passing**: activities share nothing and send each other messages. In 1978, Tony Hoare described programs that way in "Communicating Sequential Processes", a paper from his years in Belfast. Each process has its own variables, they work together only by input and output, and the sender waits until the receiver is ready [9]. The authors of Go name this paper as the origin of their approach and made a slogan of it: "Do not communicate by sharing memory; instead, share memory by communicating" [10].

In Go, a message travels through a **channel**: a typed connection into which one goroutine puts values and from which another takes them.

```go {file=rides_channel.go}
	calls := make(chan string)
	door := func(name string) {
		for range 1_000_000 {
			calls <- name
		}
	}
	var doors sync.WaitGroup
	doors.Go(func() { door("north") })
	doors.Go(func() { door("south") })
```

`calls <- name` sends, and it waits until somebody takes the value. This is the arrow that you read as "wait for" in chapter @operating-system.

```go {file=rides_channel.go}
	go func() {
		doors.Wait()
		close(calls)
	}()

	rides := map[string]int{}
	for name := range calls {
		rides[name]++
	}
	fmt.Println(rides)
```

`range calls` takes one message after the other until the channel is closed. `close` says "nothing more will come", and only the side that sends can know that. Here a third goroutine waits for both doors and then closes. Leave out the `close`, and the loop waits forever. You have just met the word for that.

```console {os=all}
$ go run rides_channel.go
map[north:1000000 south:1000000]
```

The map has no lock, and it needs none: only one goroutine ever touches it. The race detector agrees.

`select`, which you have seen in `watch`, waits for several channels at once and takes the first one that is ready. `ctx.Done()` and `time.After` both return a channel.

Is that better than a lock? For a number, a lock is shorter and faster, and the manual of Go says so itself: this approach "can be taken too far" [10]. Channels are good where work or data moves on from one to the next. Locks are good where many need short access to the same thing. Aimee uses both.

### Let it crash: processes and supervisors in Erlang and Elixir

What if somebody calls in nonsense, and the one person at the list faints? In Go, a panic in one goroutine that nobody catches ends the whole program, with all the others in it. So Aimee checks its input and returns errors, and a broken note is reported and skipped.

Erlang was designed the other way round, and Elixir, a younger language, runs on the same virtual machine. All code there runs in *processes*. They have nothing to do with those of the operating system: they are far lighter, share no memory, and only send each other messages. When one of them dies, the state of the others is untouched [11]. Joe Armstrong, one of the makers of Erlang, gave the principle in 2003 as "let some other process fix the error" [12]. In short, people say *let it crash*.

The other process is a **supervisor**: it does no work of its own, watches the workers and starts a new one when one dies [13]. Here a desk keeps the number of seats taken. It can add, and it expects numbers:

```elixir {file=desk.exs}
  def start_link(_), do: GenServer.start_link(__MODULE__, 0, name: Desk)
  def init(taken), do: {:ok, taken}

  def handle_cast({:book, seats}, taken), do: {:noreply, taken + seats}
  def handle_call(:taken, _from, taken), do: {:reply, taken, taken}
end

{:ok, _} = Supervisor.start_link([Desk], strategy: :one_for_one)
```

`handle_cast` takes a message and returns the new state, `handle_call` answers a question, and `init` says that every desk begins with 0. The rest of the file books 2 seats, then `"two"` seats, then 3, and asks for the number after the first and the last booking. What does it print? (On Ubuntu, `sudo apt install elixir` brings what you need.)

```console {os=all}
$ elixir desk.exs
taken: 2
... [error] GenServer Desk terminating
** (ArithmeticError) bad argument in arithmetic expression
...
taken: 3
```

The desk died of the word, and there is no line in the program that catches this. The supervisor started a new desk, and the third message was answered as if nothing had happened. But the two seats from before are gone.

That is the price, and also the point. After an unexpected error, nobody knows what else in the state is wrong, so the new process begins with a clean one. Whatever must survive has to be kept elsewhere, in a file or a database. Against a fault that comes every time, a new start does not help either: after more than three within five seconds, Elixir's supervisor gives up by default and dies itself [14]. Then it is the turn of the supervisor above it.

You know this pattern on a larger scale. `Restart=on-failure` makes systemd the supervisor of `aimeed`, which builds its index anew from the files. So expected errors are handled in the program, such as a note that is not in UTF-8. For the unexpected ones, a clean new start is often better than a guess.

## Async and await: waiting without blocking

The third way uses one single thread. It fits programs that mostly wait, such as one that asks three services over the network. **Asynchronous programming** means that a function gives up its turn whenever it has to wait, and another one continues in the meantime. Python shows it best:

```python {file=waiting.py}
async def ask(station):
    await asyncio.sleep(1)  # stands for an answer that takes a second to arrive
    return f"{station}: ready"
```

`async def` makes a function that can pause. `await` marks the places where it does. It is the cook again: one person, several pots, and nobody stands in front of one pot until it boils. `main` asks three stations in two ways:

```python {file=waiting.py}
    for station in ("north", "south", "west"):
        print(await ask(station))
    print(f"one after the other: {time.perf_counter() - start:.1f} s")

    start = time.perf_counter()
    print(await asyncio.gather(ask("north"), ask("south"), ask("west")))
    print(f"all at once: {time.perf_counter() - start:.1f} s")
```

`gather` starts all three and waits until the last one is done. Predict both times:

```console {os=all}
$ python3 waiting.py
north: ready
south: ready
west: ready
one after the other: 3.0 s
['north: ready', 'south: ready', 'west: ready']
all at once: 1.0 s
```

Three seconds of waiting fit into one. Nothing was computed faster.

Now the trap. Replace `await asyncio.sleep(1)` by `time.sleep(1)`, which waits without giving up its turn, and run it again. The second time is now `3.0 s` too. One function that blocks stops all the others, and there is no error message. A long calculation does the same. The manual of Python warns about both [15]. It is a common mistake in generated code, because the program still gives the right answers.

Races do not disappear either. Between two `await`s, nobody else gets a turn, so `rides = rides + 1` is safe. But if there is an `await` between the question about the free seat and the booking, the seat can be sold twice, on one thread.

Rust has `async` and `await` as well, with a library that does the switching. Go does not have them, because every goroutine gives way by itself when it waits.

| Model | What is shared | Typical mistake | Good for |
|---|---|---|---|
| Threads with locks | everything | forgotten lock, deadlock | short access to common data |
| Message passing | nothing, messages move | nobody receives, or nobody closes | work that is handed on |
| `async` and `await` | everything, but only one runs at a time | a call that blocks | very many things that wait |

The threads of Python are a special case. In the usual version, a global lock lets only one of them carry out Python code at a time, so they help with waiting but not with computing [16]. A version without that lock exists.

## Why Rust refuses the data race

Go finds the data race while the program runs, if you ask, and if that part runs. Rust finds it earlier. Here are the two doors, one call for each:

```rust {file=rides.rs}
fn main() {
    let mut rides = 0;
    thread::scope(|doors| {
        doors.spawn(|| door(&mut rides));
        doors.spawn(|| door(&mut rides));
    });
    println!("{rides} of 2000000");
}
```

`door` gets a `&mut u32` and adds one a million times. `thread::scope` waits at its end for all threads that were started in it.

```console {os=all}
$ rustc --edition 2024 rides.rs
error[E0499]: cannot borrow `rides` as mutable more than once at a time
  --> rides.rs:14:21
...
13 |         doors.spawn(|| door(&mut rides));
...
   |         |           first mutable borrow occurs here
...
14 |         doors.spawn(|| door(&mut rides));
...
   |                     second mutable borrow occurs here
```

You know this rule from chapter @memory: either one reference that may change, or any number that may only read. It was introduced there against pointers to memory that has moved. A data race needs two accesses at the same time, one of them writing, and the rule forbids exactly that pair. The two problems have one root.

The way out is the lock, and in Rust it contains the number:

```rust {file=rides_fixed.rs}
    let rides = Mutex::new(0);
    let door = || {
        for _ in 0..1_000_000 {
            *rides.lock().unwrap() += 1;
        }
    };
```

The only way to the number leads through `lock()`. Forgetting the pen is no longer possible, and it is given back by itself at the end of the statement. The program prints `2000000 of 2000000`.

What Rust does not prevent: a deadlock, and a race condition of several steps. If you lock, read, unlock, and then lock again to write, the program compiles and loses children. Its own documentation says plainly that Rust "does not prevent general race conditions" [17]. And in `unsafe` code, you are responsible for data races too.

## Limit the work in progress

Goroutines are cheap. Why not start one for every note? `crowd.go` does that. Each goroutine opens its file and holds it for a tenth of a second, as if the drive were slow.

For this you need the new state of Aimee. Commit your own work, make a branch as in chapter @source-to-machine, and say goodbye to the simple splitter. It has served its time: from here on only the library is used and tested, and Git keeps the old program.

```console {os=all}
$ git commit -a -m "My state before the index"
$ git switch -c index
$ git rm splitter/split.rs splitter/split.c
```

Then copy from the folder `concurrency` of the repository: the folders `cmd`, `index` and `reader`, and the files `query/date.go`, `crowd.go`, `lost.go`, `test_splitter.py`, `Makefile` and `README.md`. Everything else in `query` stays as you wrote it.

```console {os=all}
$ git diff --stat
 Makefile                | 27 +++++++++-------------
 README.md               |  7 +++---
 cmd/aimee-query/main.go | 14 +-----------
 cmd/aimeed/main.go      | 59 ++++++++++++++++++++++++++++++++++++++++++++++---
 test_splitter.py        | 18 +--------------
 5 files changed, 73 insertions(+), 52 deletions(-)
```

Put your target `check` back into the `Makefile`. **What changed**, in reading order:

| File | What it does |
|---|---|
| `index/index.go` | new: the index with its lock, which you know from above |
| `reader/reader.go` | new: reads many notes with a fixed number of workers |
| `cmd/aimeed/main.go` | fills the index at the start, keeps it up to date and answers queries |

Make a big folder as in chapter @faster, if it is gone. Then allow this one shell only 64 open files:

```console {os="Linux, macOS"}
$ python3 big.py big 2000
$ go build -o bin/ crowd.go
$ (ulimit -n 64; bin/crowd big)
1943 of 2000 could not be opened
```

Every system has such a limit, only higher. Each goroutine also holds the text of its note in memory. What the goroutines themselves cost is little. What they hold on to is the problem.

The cure is a fixed number of workers, called a *worker pool*. The package `reader` has one function:

```go {file=reader/reader.go}
func Read(ctx context.Context, folder string, names []string, workers int,
	use func(Document)) {
	jobs := make(chan string)
	var group sync.WaitGroup
	for range max(workers, 1) {
		group.Go(func() {
			for name := range jobs {
				use(read(folder, name))
			}
		})
	}
	handOut(ctx, jobs, names)
	group.Wait()
}
```

Each worker takes a name from the channel, reads the file, hands the document to `use`, and takes the next one. However long the list is, there are never more documents in progress than workers. `use` is called by several workers at the same time, and the comment above `Read` says so, because the caller has to know.

```go {file=reader/reader.go}
	defer close(jobs) // tells the workers that nothing more will come
	for _, name := range names {
		select {
		case jobs <- name:
		case <-ctx.Done():
			return
		}
	}
```

This is the inside of `handOut`. A name is handed over only when a worker is free, so whoever produces work is slowed down to the speed of those who do it. This is called *backpressure*. If somebody presses Ctrl and C, `ctx` ends, and no new work is given out.

`aimeed` joins the pieces. `use` puts each document into the index and reports those that cannot be read:

```go {file=cmd/aimeed/main.go}
	reader.Read(ctx, folder, slices.Sorted(maps.Keys(state)), workers, use)
	took := time.Since(start).Milliseconds()
	fmt.Printf("Indexed %d notes in %d ms, workers: %d\n", notes.Len(), took, workers)

	go answer(os.Stdin, notes)
	return watch.Folder(ctx, folder, every, state, func(change watch.Change) {
		if change.Kind == "deleted" {
			notes.Delete(change.Name)
		} else {
			reader.Read(ctx, folder, []string{change.Name}, 1, use)
		}
		fmt.Printf("%s: %s\n", change.Kind, change.Name)
	})
```

`answer` runs in a goroutine of its own. It reads queries from the keyboard, one per line, while the loop in `watch` keeps the index up to date. Two activities, one index: this is why it has a lock. A real door for other programs comes with chapter @networking. Build and ask:

```console {os="Linux, macOS"}
$ make
$ AIMEE_NOTES=collection bin/aimeed
Watching collection: 40 notes
Indexed 40 notes in 0 ms, workers: 4
terrace not winter
  2026-05-23-terrace-boards.txt
  2026-06-11-roof-cafe.txt
Found: 2
```

You type the fourth line. With `AIMEE_NOTES=notes`, add a note in a second terminal and search for one of its words: it is found without a new start.

**Windows:** Build with `go build -o bin/ ./cmd/aimeed`, and set `AIMEE_NOTES` as in chapter @operating-system.

> **Careful:** The service now opens the notes. As user `aimee` it needs the right to read them, so a note with `600` appears as "Skipped" in the journal.

### How many workers?

`AIMEE_WORKERS` sets the number, and without it `aimeed` takes the number of cores. Write down what four workers will gain over one with the 2,000 reports in `big`. Then measure:

| Notes in `big` | 1 worker | 4 workers | 16 workers | 64 workers |
|---|---|---|---|---|
| as they are | 278 ms | 244 ms | 219 ms | 212 ms |
| each file 5 ms slower | 10.7 s | 2.8 s | 0.75 s | 0.31 s |

(Fastest of twelve runs in the first row, of three in the second, on the machine named at the top.)

The first row is a disappointment, and you can explain it with chapter @faster. The files are already in the memory of the kernel, so there is hardly any waiting. The insertion into the maps happens under the lock, one note at a time, and no worker can speed that up. This is Amdahl's law with a lock as the part that stays.

For the second row, we put `time.Sleep(5 * time.Millisecond)` in front of `os.ReadFile`, as if the notes lay on a slow drive in the network. Now nearly all the time is waiting, and 64 workers help on four cores. The right number depends on what the workers do, so it is a setting, and you measure it.

`make test` tests the new packages, and `make race` runs the Go tests with the race detector. Run it after every change to code that several goroutines use.

## Exercise: lose an entry on purpose

### Part A: a lock everywhere, and still (15 minutes)

`lost.go` has a small index. Two workers add the same word for two different notes, 100,000 times with a new word:

```go {file=lost.go}
func add(word, name string) {
	names := get(word)
	if !slices.Contains(names, name) {
		set(word, append(slices.Clone(names), name))
	}
}
```

`get` and `set` each take the lock and give it back. Write down two predictions: does it lose entries, and does the race detector report anything? Then run both:

```console {os=all}
$ go run lost.go
$ go run -race lost.go
```

Draw the order of the steps in which an entry gets lost, as in the figure at the start.

### Part B: repair it (15 minutes)

Change `lost.go` so that no entry is lost. Do not make it a program with a single worker. Repeat the experiment at least ten times. How many runs do you need before you believe it?

### Part C: take the lock away from Aimee (10 minutes)

Put `//` in front of the two lines with `lock` in `Put`, in `index/index.go`. Run `go test ./index` three times, then `make race`. What does each of them tell you? Put the lines back.

### Part D: on your own (30 minutes)

`python3 aimee.py add` has had a race since chapter @files-and-errors. Add the same note twenty times at the same moment, into a new folder:

```console {os="Linux, macOS"}
$ mkdir twenty
$ for i in $(seq 20); do python3 aimee.py --notes twenty add Wash the car. & done; wait
$ ls twenty | wc -l
```

`&` starts a command and does not wait for it. Repeat this with new folders until notes are missing. These are twenty processes with no common memory, so what do they share? Find the check and the act in `notes.py`, and repair it. A lock from this chapter will not help, because it lives in the memory of one process. Look up what the mode `"x"` of `open` does. There is no solution for this part.

<details>
<summary>Hints for the solution</summary>

**Part A.** Yes and no. We lost between 8 and 14 of 200,000 entries, and once 70 with `-race`, which changes the speed. The race detector reported nothing, because there is no data race: every single access holds the lock. The order that loses an entry: worker A gets the empty list, worker B gets the empty list, A sets `[a.txt]`, B sets `[b.txt]`. It is the fire station again.

**Part B.** Reading, checking and writing must happen under *one* lock:

```go
func add(word, name string) {
	lock.Lock()
	defer lock.Unlock()
	if !slices.Contains(index[word], name) {
		index[word] = append(index[word], name)
	}
}
```

Do not call `get` in there. It would wait for the lock that `add` holds, forever. How many runs are enough? None are, strictly speaking. Runs can show that the fault is there. That it is gone, you know from the argument that nobody can come between the check and the act.

**Part C.** `go test` ended with `fatal error: concurrent map writes` or `concurrent map read and map write`. The maps of Go contain a check that often notices this, but not always. `make race` says `DATA RACE` and names the line in `Put` or `remove` and the test that called it.

**Part D.** Only a direction. What the processes share is the folder. `path.exists()` is the question, and `os.replace` in `save` is the act. Between them, another process can ask the same question. The misleading message "I cannot find the folder", which you may see, has the same cause: two processes use the same temporary file.

</details>

### How to check your solution

- Part A: your drawing has four steps, and the two `get` come before the first `set`.
- Part B: `0 of 200000 entries lost` in every run. For the counter-check, put the old `add` back: entries are lost again on the same machine. Without that, zero might only mean that you were lucky.
- Part C: after you put the lines back, `make race` is silent.
- Part D: twenty files after each of ten attempts, where the old version lost some.

## Summary

- Concurrent activities take turns, parallel ones run at the same instant. Waiting gains from the first, computing from the second.
- A race condition is a result that depends on the order of the steps. A data race is about single accesses: two activities use the same memory without an order, and at least one of them writes.
- A lock protects a sequence of steps. What belongs together, such as checking and acting, must happen under one lock.
- Locks that are taken in different orders can end in a deadlock.
- Channels hand data on, so that only one goroutine at a time has it. A supervisor replaces a worker that died, and the new one starts with a clean state. `async` lets one thread wait for many things.
- Data that nobody changes needs no protection.
- Rust refuses a data race when compiling, Go finds it when it happens in a run with `-race`. Neither finds two clicks for one seat.
- A fixed number of workers keeps the work in progress small.

Matteo got a ride after all, at the end of the day and in the front seat. The fire station now has one list on paper and one pen, on a string.

### Review questions

1. Your program counts correctly in a hundred runs. Why does that prove little, and what do you do instead?
2. What is the difference between a data race and a race condition? Give an example of the second without the first.
3. An AI proposes to speed up a program that computes prime numbers with `asyncio`. What do you say?
4. A function holds the lock of the index and calls another function that takes the same lock. What happens?
5. Why does `reader.Read` need no lock for the list of names, although several workers take names from it?

<details>
<summary>Answers</summary>

1. The order that causes the fault may be rare, and it depends on machine and load. Run the tests with the race detector, and find out for all shared data what protects it.
2. A data race is an unordered access to the same place in memory, with at least one write. A race condition is any result that depends on the order. The seat that is sold twice, with a lock around each single step, is a race condition without a data race.
3. It gains nothing. `asyncio` uses waiting time, and computing prime numbers never waits. Several processes on several cores could help.
4. It waits for itself, forever: a deadlock with a single lock. In `Index`, only the functions that others call take the lock, and `remove` and `find` rely on it.
5. The list is read by one goroutine alone, in `handOut`. The names go through a channel, and each one reaches exactly one worker.

</details>

### New terms

race condition, concurrency, parallelism, thread, scheduler, context switch, shared memory, data race, lock, deadlock, goroutine, message passing, channel, asynchronous programming. Short explanations are in the glossary (chapter @glossary).

### What comes next

Every race in this chapter had somebody who wrote. What if a language let nobody write? You could not lose an entry in it, and you could not say `rides = rides + 1` either, because no name ever gets a second value. How anybody counts to two million under these conditions is the question of chapter @haskell.

## Sources {-}

1. Andrew Gerrand: "Concurrency is not parallelism", The Go Blog, 2013, on a talk by Rob Pike, <https://go.dev/blog/waza-talk>
2. Linux man-pages, sched(7), <https://man7.org/linux/man-pages/man7/sched.7.html>
3. David Young: "C11 Fails to Define Data Races Involving Interrupts", 2017, on section 5.1.2.4 of the C standard, <https://runtimeverification.com/blog/c11-fails-to-define-data-races-involving-interrupts>
4. "The Go Memory Model", <https://go.dev/ref/mem>
5. Go documentation, "Data Race Detector", <https://go.dev/doc/articles/race_detector>
6. Edsger W. Dijkstra: "Cooperating sequential processes" (EWD123), <https://www.cs.utexas.edu/~EWD/transcriptions/EWD01xx/EWD123.html>
7. C. A. R. Hoare: "Monitors: An Operating System Structuring Concept", Communications of the ACM, October 1974, <https://www.engineering.upenn.edu/~cis5050/hoare-monitors.pdf>
8. Go documentation, "Frequently Asked Questions", section "Why goroutines instead of threads?", <https://go.dev/doc/faq>
9. C. A. R. Hoare: "Communicating Sequential Processes", Communications of the ACM, volume 21, number 8, August 1978, <https://www.cis.upenn.edu/~lee/07cis505/Lec/78Hoa.pdf>
10. Go documentation, "Effective Go", section "Concurrency", <https://go.dev/doc/effective_go>
11. Elixir documentation, "Processes", <https://hexdocs.pm/elixir/processes.html>, read in the source text at <https://github.com/elixir-lang/elixir>
12. Joe Armstrong: "Let some other process fix the error (Long)", mailing list erlang-questions, 24 April 2003, <https://erlang.org/pipermail/erlang-questions/2003-April/008648.html>
13. Erlang/OTP documentation, "OTP Design Principles", section "Supervision Trees", <https://www.erlang.org/doc/system/design_principles.html>, read in the source text at <https://github.com/erlang/otp>
14. Elixir documentation, "Supervisor", <https://hexdocs.pm/elixir/Supervisor.html>, read in the source text at <https://github.com/elixir-lang/elixir>
15. Python documentation, "Developing with asyncio", section "Running Blocking Code", <https://docs.python.org/3/library/asyncio-dev.html>
16. Python documentation, "threading: Thread-based parallelism", <https://docs.python.org/3/library/threading.html>
17. The Rustonomicon, "Data Races and Race Conditions", <https://doc.rust-lang.org/nomicon/races.html>

Greta, Yusuf, Matteo, Ida and the open day are invented, and so are the reports in `big`.
