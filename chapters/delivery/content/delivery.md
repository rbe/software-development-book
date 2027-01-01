# Continuous delivery: from commit to user

**Learning goal:** After this chapter you can have every change tested and delivered automatically, and take back a bad one.

**Prerequisites:** chapters @versions, @first-tests and @cloud. Start with your state from chapter @cloud, with the practice server running and Aimee on it. On Windows, go on in Ubuntu under WSL, as in chapter @cloud.

> **Tested with:** Every program, command and output was run on Ubuntu 26.04 LTS with Podman 5.7.0, podman-compose 1.5.0, Git 2.53.0, Gitea 29.0.0 and its runner 6.2.1, on 29 December 2026. The rented server, the Git server and the runner were containers on one computer. Two steps joined the pipeline on 31 December 2026: `merged.sh` for pull requests, and `make holes`. We ran both by hand, together with `make check`, and an independent program, `actionlint`, checked the YAML file. Then the longer pipeline ran in Gitea too, for pushes and for two pull requests, with changed settings for our network. For `make holes`, our machine could not reach the database, so we used a copy built from its public source, state of 9 December 2026. The key and the variable were stored through Gitea's interface for programs, and the page for them was only read. Not tried out: a real server, Forgejo, GitHub Actions, OpenTofu and macOS. On 1 January 2027, the tests of this chapter also passed on Windows, in Ubuntu under WSL. What is said about those services comes from their documentation, state of December 2026.

## Friday, 5 p.m.: why delivery by hand goes wrong

Signe looks after the pumps of a village swimming pool, and the notes about them are in Aimee, on a rented server. On Friday at five, Signe corrects one word on the login page. One word. Then comes the usual round: Signe builds the image, sends it to the server, restarts Aimee and leaves for the weekend.

On Saturday morning, a pump makes a noise like a coffee machine. The volunteer on duty wants to look up which valve comes first, and cannot log in. On Thursday, Signe had begun to rebuild the login, and the half-finished work was still lying in the same folder. The image contains what is in the folder.

No single step was difficult. There were a dozen of them, the tests were left out because it was only one word, and nobody could say afterwards what exactly was running on the server.

Nobody asked Signe about the tests, because nobody else was there. A machine that delivers does ask, even at midnight, and it never thinks that it is only one word. It has to ask everybody. An assistant's ten changes in an afternoon look more convincing than ours, and go through the same gate.

This chapter builds that gate. It consists of small scripts, which you can start by hand, and of a service that starts them for you. We use Gitea, a Git server that runs on your own computer. The last part of [the section on the pipeline](#the-pipeline) says what changes with another service.

## Continuous integration: every change is tested

**Continuous integration** means that everybody brings their work into the common `main` in small pieces, at least once a day, and that a machine builds and tests each piece. Kent Beck made it a practice of Extreme Programming in the 1990s [1]. The problem back then was the opposite habit: everybody worked alone for months, and then came a phase of merging whose length nobody could predict.

The daily merging is the core of it, not the machine. You know the reason from chapter @versions: conflicts grow with time. Two rules make it work. If `main` is red, repairing it comes before everything else. And the tests stay fast, because nobody waits half an hour for an answer. Ten minutes is the old rule of thumb [1].

What exactly is tested? One command has to say it, the same for you and for the machine. Aimee gets a new target in its `Makefile`:

```makefile {file=Makefile}
check: test
	test -z "$$(gofmt -l .)"
	go vet ./...
	cargo fmt --check --manifest-path splitter/Cargo.toml
	cargo fmt --check --manifest-path nearest/Cargo.toml
	python3 -m mypy --strict aimee.py
```

`test` builds everything and runs the tests in Go and Python, which call the Rust libraries too. Then come the formatters and checkers of all three languages. `gofmt -l` lists the files with a wrong format, and `test -z` fails if the list is not empty. (`make` wants `$$` where the shell should see `$`.) The first run found a badly formatted file in `nearest`, which had been lying there since chapter @semantic-search.

Now fetch the new state from the folder `delivery` of the [examples](https://github.com/rbe/software-development-examples), in the four steps of section @copy-a-new-state-and-keep-your-own. Commit first, because your `Makefile` gets replaced:

```console {os=all}
$ git commit -a -m "My Aimee in the cloud"
$ git switch -c delivery
$ git diff --stat
$ git status --short -uall
```

Copy before you look. In our folder, 20 old files change and 21 new ones arrive. If you had a target `check` of your own, take over what ours does not have. **What changed**, in reading order:

| File | What it does |
|---|---|
| `Makefile` | `check`: the one command that says whether a change is good |
| `delivery/image.sh`, `delivery/deliver.sh` | build and try an image, bring it to the server |
| `delivery/receive.sh` | lies on the server, takes images and switches between them |
| `.gitea/workflows/deliver.yaml` | calls all this after each push |
| `feature/feature.go` | switches for parts of the program |

Run `make check`. It must be green before you go on. Then commit the new state and bring your branch into `main`, because from now on, only `main` is delivered:

```console {os=all}
$ git add -A
$ git commit -m "Aimee with a pipeline"
$ git switch main
$ git merge delivery
```

## The pipeline

**Continuous delivery** goes further: the software is always in a state in which it can be delivered, and delivering is one step that needs no courage. Jez Humble and David Farley gave the idea its name with their book [2]. If each change that passes is delivered without asking anybody, that is called *continuous deployment* [2]. For Aimee, we do that.

The **pipeline** is the way that a change takes, station by station. Each station can stop it:

![Five stations from left to right: commit, tests, image, server, visitor. Every branch goes through tests and image, only main goes on to the server. Below each station stands what stops a change there. From the visitor, an arrow leads back to the server for faults that no station has noticed.](../images/pipeline.svg)
*Figure: Four stations can stop a change by themselves. For everything that gets past them, there is the way back.*

### One image, named after its commit

The second station is a script of a dozen lines. This is its beginning:

```sh {file=delivery/image.sh}
test -z "$(git status --porcelain)" || { echo "There are changes without a commit."; exit 1; }
id=$(git rev-parse --short=12 HEAD)
image=localhost/aimee:$id
podman build ${AIMEE_BUILD_OPTIONS:-} --build-arg VERSION="$id" -t "$image" .
```

The first line would have saved Signe's weekend: it refuses to build from a folder that holds more than the last commit. The image gets the number of that commit as its name, and `aimeed` learns it too, as its version. So once the pipeline has run, everybody can ask what is live, without a login:

```console {os="Linux, macOS"}
$ curl -K rehearsal/visitor https://aimee.test/health
{"well":true,"version":"63e7719c62b3"}
```

`well` says that the database answers too. The rest of the script starts the image once, with an empty database and the invented notes, and asks it the same question. This finds what no unit test sees. Our new package `feature`, for example, had to be named in `.containerignore`. Without that line, all tests are green, and there is no image.

The image that was tried out is the one that travels. Nobody builds it again on the server, because then it would be another one.

### The server lets in three commands

At the other end waits `delivery/receive.sh`. It lies on the server and knows three words:

```sh {file=delivery/receive.sh}
case ${1:-} in
load) podman load --quiet ;;
release)
	case ${2:-} in "" | *[!0-9a-f]*) echo "This is no version."; exit 2 ;; esac
	switch "localhost/aimee:$2"
	echo "$(date -u +%FT%TZ) release $2" >> releases ;;
back)
	switch localhost/aimee:before
	echo "$(date -u +%FT%TZ) back" >> releases ;;
*) echo "I know only load, release ID and back."; exit 2 ;;
esac
```

`load` reads an image, `release` makes it the live one, and `back` returns to the one from before. The file `releases` remembers what happened when. "What did we change just before it broke?" is the first question in every outage, and here is the answer. `switch` is explained in [the section about the way back](#rollback-the-way-back).

The first time, you put the files on the server yourself:

```console {os="Linux, macOS"}
$ cp public.env.example public.env
$ git add public.env
$ git commit -m "Describe the server"
$ sh delivery/server.sh apply
```

### Secrets in the pipeline

The pipeline needs a key for the server. It gets one of its own, so that you can take it away without locking yourself out:

```console {os="Linux, macOS"}
$ ssh-keygen -t ed25519 -N "" -C pipeline -f ~/.ssh/aimee-pipeline
$ echo "restrict,command=\"sh aimee/receive.sh\" $(cat ~/.ssh/aimee-pipeline.pub)" | ssh server "cat >> .ssh/authorized_keys"
$ echo "aimee.test $(ssh server cat /etc/ssh/ssh_host_ed25519_key.pub)" > delivery/known_hosts
```

It has no password, because no human will be there to type it. That is why it may do so little: with `command`, it starts `receive.sh` and nothing else. Try it as a thief. What do you get for `cat aimee/.env`?

```console {os="Linux, macOS"}
$ ssh -F none -i ~/.ssh/aimee-pipeline -p 2222 aimee@127.0.0.1 cat aimee/.env
I know only load, release ID and back.
```

The third command above answers the opposite question: how does the pipeline know that this is your server? The public key of the server goes into Git, fetched over a connection that you already trust. Many guides switch this check off with `StrictHostKeyChecking=no`. Then the pipeline delivers to anybody who answers.

The private key must never be in Git. A Git service has a place for it, usually called *secrets*: you can store a value there and use it, but not read it again. Start the practice service, then commit and push:

```console {os="Linux, macOS"}
$ podman compose -f pipeline/compose.yaml build
$ sh pipeline/begin.sh
$ git add delivery/known_hosts
$ git commit -m "Say how the server proves who it is"
$ git remote add practice http://127.0.0.1:3000/you/aimee.git
$ git push practice main
```

`begin.sh` starts two containers beside your rehearsal: the Git server, and a *runner*, the program that does the work. It prints a password for the account `you`. The push asks for it, and makes the repository. This first run ends red, because the key is missing. Open `http://127.0.0.1:3000`, log in, and go to the settings of the repository. Under "Actions" and "Secrets", add `DELIVERY_KEY` with the content of `~/.ssh/aimee-pipeline`. Under "Variables", add `AIMEE_NAME` with `aimee.test`. (The runner gets the option `privileged`, as the practice server did. Use Podman as a normal user here too.)

How well does the service guard the secret? It replaces it with `***` in every log. So we tried this on a branch, in the file that describes the pipeline:

```yaml
      - run: |
          echo "$KEY"
          echo "$KEY" | base64
        env:
          KEY: ${{ secrets.DELIVERY_KEY }}
```

The first line printed only stars. The second one printed the key in another spelling, which anybody can turn back. The service hid the beginning and the end, which are the same in every key, and showed the part that matters. GitHub warns of the same: hiding is not guaranteed, and whoever may write to a repository can read all its secrets [3].

> **Remember:** A secret in the pipeline is known to everybody who may push. What protects you is a key that can do little, and a short list of people.

What could a thief still do with ours? Deliver an image of their own, which then reads the notes. We cannot take that away from a key whose job is delivering. So write down which keys exist. The chapter ["Keys and Certificates in Operation"](https://github.com/rbe/security-book/blob/main/chapters/keys-and-certificates/content/keys-and-certificates.md) of the Security Book keeps such a register, with names and places and never the keys themselves.

| Key | Where it is | What it opens | If it is lost |
|---|---|---|---|
| `aimee` | your computer | the account `aimee`, and `root` | log in with the provider's console, replace it |
| `aimee-pipeline` | your computer, secret in the Git service | `receive.sh` | delete its line in `authorized_keys`, make a new one |

After storing it in the service, you can delete the copy on your computer. A new one is made in a minute.

### Thirty lines of YAML {#the-workflow}

Now the file that ties everything together. Gitea looks for it in `.gitea/workflows`:

```yaml {file=.gitea/workflows/deliver.yaml}
name: deliver
on: [push, pull_request]
permissions:
  contents: read
jobs:
  deliver:
    runs-on: aimee
    timeout-minutes: 15
```

On every push, to any branch, one job starts on a runner with the label `aimee`. The same happens when somebody opens or changes a pull request. `permissions` lets it read the repository and not write to it. The steps follow:

```yaml {file=.gitea/workflows/deliver.yaml}
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with: {fetch-depth: 0, persist-credentials: false}
      - name: Merge, for this trial only
        if: github.event_name == 'pull_request'
        run: sh delivery/merged.sh
      - name: Test
        run: make check
      - name: Look for known holes
        run: make holes
```

`checkout` fetches the commit, with the whole history, and forgets its own access afterwards. It is somebody else's program, and it runs in the place where your key will be. So its version is given as the number of a commit, which nobody can move to other code later, as they could with the name `v7` [3]. The two steps in the middle need a closer look, and get it in a moment. The rest of the way:

```yaml {file=.gitea/workflows/deliver.yaml}
      - name: Build and try the image
        run: sh delivery/image.sh
      - name: Deliver
        if: github.ref == 'refs/heads/main'
        run: sh delivery/deliver.sh
        env:
          AIMEE_NAME: ${{ vars.AIMEE_NAME }}
          DELIVERY_KEY: ${{ secrets.DELIVERY_KEY }}
```

If a step fails, the rest does not happen. The key reaches only the last step, and that step runs only for `main`.

`deliver.sh` hands the key to `ssh-agent`, which keeps it in memory, so that it is never written to a file. Then it does this:

```sh {file=delivery/deliver.sh}
podman save "localhost/aimee:$id" | server load
server release "$id"

# The proof comes from outside: is it really this version that visitors reach?
answer=$(curl --silent --show-error --fail --retry 5 --retry-all-errors "https://$AIMEE_NAME/health")
```

After that, it compares the version in the answer with its own. Commit something small, push, and watch the job under "Actions". With us, the first run took a minute and a half for the tests alone. With a filled cache, the whole way from the push to the visitor took about a minute. (That was before the step with the holes.)

### Test what main will be {#test-the-merge}

In chapter @teams, two branches were green and `main` was red after the merge. Each had been tested against the `main` of the past. The pipeline must therefore test what does not exist yet: `main` after the merge. This script makes it, for this one run:

```sh {file=delivery/merged.sh}
git checkout --quiet --detach
git -c user.name=trial -c user.email=trial@aimee.test merge --no-edit "${1:-origin/main}"
```

`--detach` leaves the branch, so that neither it nor `main` moves. Then the current `main` is merged in. If that ends in a conflict, the job is red already. Otherwise `make check` tests both changes together. You can do the same by hand, before you ask anybody for a review:

```console {os="Linux, macOS"}
$ git fetch practice
$ sh delivery/merged.sh practice/main
Merge made by the 'ort' strategy.
...
$ make check
$ git switch -
```

With the last command, Git warns that you leave a commit behind. That is the trial, and it may go.

GitHub and Gitea make such a merge by themselves, and `checkout` gets it for a pull request [5]. Our script then says `Already up to date.` It still helps in two cases: when `main` has moved on between the merge of the service and the run, and when you want to try the merge at your own desk.

A test helps only if nobody can walk past it. **Branch protection** is a rule of the Git service for one branch, here `main`: nobody pushes to it directly, and a pull request can be merged only when its job is green. Switch on the demand that the branch must be up to date as well [6], or the test again belongs to a `main` of the past. It costs a click more for each change. As long as nobody else can push, you may leave it out.

So a push to a branch with an open pull request starts two jobs, and they answer two questions: is the branch right by itself, and is it still right in `main`? One runner does them one after the other, and you wait twice as long. With as few changes as ours, that is fine. If it gets too slow, let a push start a job only on `main` [5]:

```yaml
on:
  push: {branches: [main]}
  pull_request:
```

A branch without a pull request is then tested by nobody but you, with `make check` before the push. We keep both, because we want to know early.

What about a pull request from a stranger, who has copied your repository and suggests something? Its job gets no secrets, at Gitea [4] as at GitHub [5], and the last step is skipped, because it is not `main`. But `make check` runs what the stranger has written, on your runner. Gitea waits for your approval before a stranger's first run [4]. Read the change before you give it.

### Holes that are found overnight {#known-holes}

`govulncheck` from chapter @other-peoples-code asks whether we call code with known holes. It needs the network, and `make check` should work on a train, so it is a target of its own:

```makefile {file=Makefile}
# Looks with the Go that builds the image, because that one is delivered. Needs the network.
holes:
	GOTOOLCHAIN=go$$(sed -n 's/^FROM .*golang:\([0-9.]*\).*/\1/p' Containerfile) \
		go run golang.org/x/vuln/cmd/govulncheck@v1.11.0 ./...
```

Why the long word `GOTOOLCHAIN`? Our first attempt left it out, and the result was a shock: 20 holes, all of them in Go's own library. The tool had looked at the Go of our computer, 1.26.8. The image is built with 1.26.12, named in the `Containerfile`. Asked about that version, it said `No vulnerabilities found.` So ask about what you deliver, and not about your desk.

This step can turn red although nobody has changed anything, because the hole was found last night. Then nothing is delivered until you have raised a version. For Aimee, that takes minutes. For a repair that does not exist yet, you must decide yourself: take the step out for a while, in a commit that says why.

### Another service, the same steps

Changing the service is little work, because the YAML file only calls commands. When your Git service is down, the commands still work from your own computer. This is what differs elsewhere:

| | Gitea on your computer | Forgejo | GitHub Actions |
|---|---|---|---|
| The file lies in | `.gitea/workflows`, or `.github/workflows` | `.forgejo/workflows`, or `.github/workflows` [7] | `.github/workflows` |
| The runner | yours, stays as it is | yours, or that of the operator | rented, a fresh one for each job |
| What is installed | what you put into its image | depends on the image | a long list [8] |
| It reaches the server | in your own network | over the Internet | over the Internet |

For GitHub Actions, two places in the file change. The events, the merge and the condition for `main` stay as they are. We have not run this version:

```yaml
    runs-on: ubuntu-26.04
    steps:
      - run: sudo apt-get update && sudo apt-get install -y mypy python3-pytest
```

Go, Rust and Podman are on the machine already [8]. A fresh runner has no cache, so everything takes longer, and depending on your plan, minutes cost money. In return, nothing from one job is left for the next. On a runner of your own, a malicious change can leave something behind. So for a repository that is open to everybody, take rented runners [3].

## Infrastructure as code

The settings on the server are still changed by hand. Suppose somebody logs in one evening and raises the limit for questions "just for a moment". Who will know that in spring?

**Infrastructure as code** means that servers, networks and settings are described in files, that these files are kept in Git like a program, and that a tool makes reality look like them. You have done half of it already: `prepare.sh`, `public.yaml`, `public.env` and the `Caddyfile` describe the whole server. What was missing is the rule that nobody changes anything past them, and a tool that notices if somebody did:

```console {os="Linux, macOS"}
$ ssh server "sed -i 's/ASK_LIMIT=50/ASK_LIMIT=5000/' aimee/.env"
$ sh delivery/server.sh
--- on the server: .env
+++ in Git: public.env
...
-AIMEE_ASK_LIMIT=5000
+AIMEE_ASK_LIMIT=50
```

The difference between description and reality is called *drift*. `sh delivery/server.sh apply` removes it, and a second look says `The server is as described.` You can run it ten times, and it changes something at most once. This is the declarative style from chapter @declarative: the file says what should be there, not which steps lead to it. Compose compares the containers with the description in the same way.

The well-known tool for this is OpenTofu, a fork of Terraform with an open license [9]. It works in the same two steps: `tofu plan` shows what would change, `tofu apply` does it [10]. It can do much more than our script. It orders the server itself, the DNS entry and the firewall through the provider's interface, and it remembers in its *state* which real thing belongs to which line [11]. For that it needs a plugin for your provider, and the state must be kept safe and shared.

We stay with plain files: there is one server, it was ordered once, and the files work with every provider. As soon as you order things repeatedly, or a second person does, take OpenTofu.

One thing stays out of the pipeline on purpose. Whoever can change `compose.yaml` can hand any folder of the account to a container. If the pipeline could do that, its modest key would open everything. So you run `server.sh`, with your own key. New programs come daily and go by themselves. New settings come rarely, and a human looks at the plan.

## Feature flags: deliver step by step

Small pieces, every day: how does that go together with a feature that takes two weeks? And with one that you do not quite trust?

A **feature flag** is a switch in the program that decides while it runs whether a new part is visible, and for whom. The code is delivered and rests. Switching it on is a separate step, and it needs no new image. In Aimee, the empty search page is to show the five newest notes:

```go {file=web/pages.go}
		if s.features.On(feature.Latest, user.Name) {
			latest, err := s.latest(user)
			if err != nil {
				failed(w, err)
				return
			}
			v.Latest = latest
		}
```

The package `feature` reads the setting `AIMEE_FEATURES`, for example `latest=fenna,ben` or `latest=all`. Its core is one line, and what nobody has named is off:

```go {file=feature/feature.go}
// On reports whether this user has the feature. What nobody has switched on is off.
func (f Flags) On(name, user string) bool {
	return slices.Contains(f[name], "all") || slices.Contains(f[name], user)
}
```

Write `AIMEE_FEATURES=latest=fenna` into `public.env`, commit, and run `sh delivery/server.sh apply`. After two seconds, fenna sees the five newest notes, and everybody else sees the page as before.

What is the use of that? Look at the end of the function that fetches the notes:

```go {file=web/pages.go}
	hits, err := s.aimee.Search(core.Owner(user.ID), "newest", "since:1900-01")
	return hits[:min(len(hits), 5)], err
```

Suppose it said `hits[:5]`, as many a first draft does. Fenna has 40 notes, and everything is fine. Ben has two, and the start page is broken. With the flag on for fenna only, nobody has noticed. With it on for all, you take one word out of a file, and two seconds later ben's page is back. Then you repair it in peace, with a test that has two notes.

Two warnings. What should `aimeed` do with a name that it does not know, because of a typing error perhaps? Refusing to start would be strict, and it would be a trap: after a rollback, the old version meets the flags of the new one. So it ignores them. And each flag doubles the number of programs that you have. Pete Hodgson compares flags with goods in a warehouse, which cost money as long as they lie there [12]. A flag that was used a second time, for something new, cost the company Knight Capital more than 460 million dollars in 45 minutes (chapter @operations). Write down for each one when it will be removed. For `latest`, that stands in the comment above its name.

## Rollback: the way back

A **rollback** puts the version from before back in place. It is the answer to a question that you should ask before each change, and that the chapter ["Running pf"](https://github.com/rbe/security-book/blob/main/chapters/running-pf/content/running-pf.md) of the Security Book puts in three parts: How do I notice that it went wrong? By when do I decide? With which command do I go back? For firewalls it is the same as for programs.

### If the new version does not start

Then the server decides, within seconds. This is the core of `switch` in `receive.sh`. `old` and `new` are the numbers of the two images, `data` is the folder of the volume:

```sh {file=delivery/receive.sh}
	podman stop aimee_aimee_1 > /dev/null 2>&1
	podman unshare tar -C "$data" --exclude=./failed -cf before.tar .
	if start "$new"; then
		podman tag "$old" localhost/aimee:before
		return
	fi
```

It stops Aimee, copies the database, starts the new version and asks it for up to 15 seconds whether it is well. (`podman unshare` lets the script read the files of the container.) If the answer is yes, the old image gets the name `before`. If not, the lines that follow show the last messages, bring the copy back, and start the old version.

Would a test not have noticed? Not always. `parts/titles.patch` holds a change that no two notes of a person may have the same title. All tests are green, the image starts. But on the server, there are two notes called "Valves":

```text
Loaded image: localhost/aimee:420069d6f3e2
It does not get well. Its last words:
migration 7: constraint failed: UNIQUE constraint failed: ...
...
Back to the version from before:
version dc31250ba43c is well
```

Only the real data knew better. The job is red, and the visitors have the old version again. They had to wait for about 20 seconds.

### If it runs, and is wrong

The more dangerous fault looks healthy. An assistant was asked to tidy up, and wrote the length of a session "in one unit":

```diff
-	sessionLasts = 7 * 24 * time.Hour
+	sessionLasts = 168 * time.Minute
```

It is an honest slip, and the number even looks right: a week has 168 hours. `make check` is green, because no test asks how long a session lasts. `well` is `true`. After three hours, the volunteers begin to complain that Aimee keeps throwing them out. What now? First go back, then think:

```console {os="Linux, macOS"}
$ ssh server sh aimee/receive.sh back
version bc5d572b9fb9 is well
```

It took two seconds, and nobody had to understand the fault first. But `main` still contains it, and the next push would deliver it again. (So would a second `back`, because `before` is now the faulty version.) So the second step follows at once:

```console {os="Linux, macOS"}
$ git revert --no-edit HEAD
$ git push practice main
```

The third step is a test that asks how long a session lasts. Without it, the same slip is welcome again next month.

### What the visitors notice

One `aimeed` stops, the other one starts, and in between nobody is there. The `Caddyfile` got one more line for that, `lb_try_duration 30s`: if Aimee does not answer, Caddy keeps trying for up to 30 seconds before it gives up [13]. We asked for the login page 40 times in a row while `back` was running. All 40 answers had the status 200, and the slowest took half a second. The counter-check without the line, during a restart: one of 20 visitors got a 502.

Larger services start the new version beside the old one and lead the visitors over, all at once or a few at a time. With one file as the database, only one `aimeed` may run. Half a second is a fair price for that.

## When the database changes too

Going back has worked so far because the old program could read the database. Suppose the next version adds a column, so that notes can be pinned. This is `parts/migration.patch`, one more step in the list from chapter @databases. It is delivered without a complaint. A visitor writes a note. Then you want to go back. Predict what happens:

```console {os="Linux, macOS"}
$ ssh server sh aimee/receive.sh back
It does not get well. Its last words:
the database has version 7, this program knows only 6
...
Back to the version from before:
version 06b6aa07a623 is well
```

The way back is closed. The old program refuses a schema that it does not know, and it is right to do so. `receive.sh` noticed, and returned to the new version. It would not help to bring back the copy from before the delivery, because the note that was written in between is not in it. (`receive.sh` does that only if the new version never got well. Nobody could write anything then.)

So a change of the database needs an order of its own. The method is known as *expand and contract*, or parallel change [14]:

| Delivery | Database | Program | Way back |
|---|---|---|---|
| 1. Expand | gets the new column, with a default | works as before | open again after this one |
| 2. Use it | stays | reads and writes the column | to 1, no note is lost |
| 3. Contract, weeks later | loses what nobody uses any more | works as before | closed, so wait long enough |

The trick is that the first delivery contains nothing but the change of the schema. It cannot be taken back, but there is hardly anything in it that could be wrong. The interesting part, with all its possible faults, comes second, and then `before` is a program that knows the new schema.

From this follows a rule: a delivered step only adds. Renaming a column means adding the new one, copying the values, using it, and removing the old one much later. And the step itself is never taken out of the list again, not even with `git revert`. We tried it. The program without step 7 was refused by the server with the message above.

> **Careful:** An AI likes to write the migration and the feature that uses it in one go. It is one task, after all. Ask for two, and deliver the first one alone.

`before.tar` on the server holds all notes, also those that somebody deletes after the delivery. [The next chapter](#chapter-operations) deals with such copies.

## Exercise: stopped, and taken back

### Part A: a change that is stopped (20 minutes)

Make a branch, put a fault in, and push it:

```console {os="Linux, macOS"}
$ git switch -c newest
$ git apply parts/stopped.patch
$ git commit -a -m "Newest notes first, but simpler"
$ git push practice newest
```

Read the patch first and predict at which station it stops. Then find the reason in the log of the job. Which version does `/health` name? Now go one step further: merge the branch into `main` against better knowledge, and push that. What do the visitors notice? Repair `main` with `git revert`.

Then answer the question of [the section on the merge](#test-the-merge): would the branch have been stopped before it reached `main`? Make a new branch, apply the patch again, and open a pull request for it on the page of the Git server.

### Part B: a change that is delivered and taken back (30 minutes)

Do the same with `parts/delivered.patch`, directly on `main`. For the proof, log in before and after, and look for `Max-Age` in the answer:

```console {os="Linux, macOS"}
$ curl -K rehearsal/visitor -i -d name=fenna --data-urlencode 'password=...' https://aimee.test/login
```

Go back, clean up `main`, and write the test that was missing. Stop the time from the moment at which you decide to go back.

### Part C: the switch (15 minutes)

Make a second user on the server, ben, log in as ben and write two notes. Switch `latest` on for fenna, then for all, then off again. How many commits, how many images and how many seconds did each step need?

### Part D: on your own (45 minutes)

Notes are to have a color. Plan the deliveries on paper before you write any code: which ones are there, what does each contain, what can you go back to after each one, and which flag do you need until when? Carry out the first one. An assistant may write the code, and you decide what goes into which commit.

And one line for Aimee: add a note on what surprised you when a machine took over the delivery.

<details>
<summary>Hints for the solution</summary>

**Part A.** The tests stop it: `TestNewest` in `core` compares the order. On `main` too, the steps after the red one are skipped, and `/health` names the old version. `git revert HEAD` is enough if Git has only moved `main` forward. If there was a merge commit, use `git revert -m 1 HEAD`. The pull request gets a job of its own, with the step "Merge, for this trial only". It ends red at "Test", before anything has reached `main`.

**Part B.** In `web`, there is a test for the cookie on an address with `https`. Look at `MaxAge` there, and write the expected value as a number: 604800. If the test calculates with `sessionLasts` itself, it finds nothing.

**Part C.** One commit for each step and no new image, if you run `server.sh` yourself. The push starts the pipeline all the same. It delivers the new commit, although no program has changed.

**Part D.** Delivery 1: the column with a default. Delivery 2: showing and choosing colors, behind a flag. Delivery 3: remove the flag. There is nothing to contract, because no old column becomes useless.

</details>

### How to check your solution

- **A:** The job is red at "Test", "Deliver" was skipped, and `ssh server cat aimee/releases` has no new line.
- **B:** `Max-Age` is 604800, then 10080, then 604800 again. `releases` shows the release, then `back`, then the release of your repair. Counter-check: with the patch, your new test is red.
- **C:** Ben's page shows "Latest notes" only while the setting says `all`, or names him.
- **D:** After your first delivery, deliver any harmless change, then type `back`. It must work. If it does not, there was more than the column in your first delivery, or you delivered the change along with it.

At the end, `podman compose -f pipeline/compose.yaml down -v` deletes the Git server and the runner. Keep the rehearsal for [the next chapter](#chapter-operations). If you tried `parts/migration.patch` and do not want to keep the column, begin with a new practice server.

## Summary

- One command says what "tested" means, for you, for an AI and for the machine. Small changes reach `main` every day.
- A pull request is tested together with the current `main`, and a protected `main` accepts only what is green.
- The pipeline calls scripts that also work by hand. So you can change the service, and look for faults at your own desk.
- One image is built, tried out and delivered, and its name is the commit. The proof is the answer that a visitor gets.
- Everybody who may push can use the secrets of the pipeline. Give it a key of its own that can do little.
- The server is described in Git. A look at the difference comes before each change.
- A feature flag separates delivering from switching on, and it is the fastest way back.
- Go back first, then repair `main`, then write the test. Change the database alone and before the program that needs it.

Signe still corrects words on Fridays at five. After `git push`, it takes a minute until the word is right, or until there is a red mark. The half-finished login lies on a branch, where it bothers nobody. The pump has been repaired. It was the second valve.

### Review questions

1. Why does the image get the number of the commit as its name, and not simply `latest`?
2. A log shows `***` in place of a secret. Is the secret safe?
3. Why may the pipeline deliver images, but not change `compose.yaml`?
4. What is the difference between delivering a feature and switching it on?
5. After `back`, everything runs again. Why are you not finished?
6. A version adds a column and uses it at once. Why is that a bad delivery?
7. The branch is green, and the pull request for it is red. How can that be?

<details>
<summary>Answers</summary>

1. With the number, you can say what is running, go back to a certain version, and compare the answer from outside with what you wanted to deliver.
2. No. A changed spelling gets through, and everybody who may change the pipeline can use the secret.
3. With `compose.yaml`, a container can get any folder of the account. The key of the pipeline would then open everything.
4. After delivering, the code is on the server and rests. Switching it on changes a setting, for some users or for all, without a new image.
5. `main` still contains the fault, and the next delivery brings it back. The test that would have found it is missing too.
6. If the use is faulty, you cannot go back, because the old program does not know the new schema.
7. The job for the pull request tests the branch together with the current `main`. Something there does not fit with the change, although Git may see no conflict.

</details>

### New terms

continuous integration, continuous delivery, pipeline, branch protection, infrastructure as code, rollback, feature flag. Short explanations are in the glossary (chapter @glossary).

### What comes next

The pipeline looks at Aimee for a few seconds after each delivery, and then it turns away. What happens at three in the morning, when the disk is full, or in a week, when the answers slowly get worse? Somebody has to keep looking, and has to know whom to wake. Chapter @operations is about that, and about copies that you have really tried out.

## Sources {-}

1. Martin Fowler: "Continuous Integration", version of 18 January 2024, <https://martinfowler.com/articles/continuousIntegration.html>
2. Martin Fowler: "Continuous Delivery", 30 May 2013, <https://martinfowler.com/bliki/ContinuousDelivery.html>
3. GitHub documentation, "Secure use reference", <https://docs.github.com/en/actions/reference/security/secure-use>
4. Gitea, version 29.0.0, source text: `services/actions/notifier_helper.go` (the approval of a pull request from a stranger) and `models/secret/secret.go` (secrets), <https://github.com/go-gitea/gitea/tree/v29.0.0>
5. GitHub documentation, "Events that trigger workflows", section `pull_request`, <https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows>, and "Using secrets in GitHub Actions", <https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets>, read in the source text at <https://github.com/github/docs>
6. GitHub documentation, "About protected branches", <https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches>, read in the source text
7. Forgejo documentation, "Forgejo Actions", <https://forgejo.org/docs/latest/user/actions/overview/>
8. GitHub, list of the software on the runner Ubuntu 26.04, image of 14 December 2026, <https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md>
9. OpenTofu, "Frequently asked questions", <https://opentofu.org/faq/>
10. OpenTofu documentation, "The Core OpenTofu Workflow", <https://opentofu.org/docs/intro/core-workflow/>
11. OpenTofu documentation, "Purpose of OpenTofu State", <https://opentofu.org/docs/language/state/purpose/>
12. Pete Hodgson: "Feature Toggles (aka Feature Flags)", 9 October 2017, <https://martinfowler.com/articles/feature-toggles.html>
13. Caddy documentation, directive `reverse_proxy`, <https://caddyserver.com/docs/caddyfile/directives/reverse_proxy>, read in the source text at <https://github.com/caddyserver/website>
14. Danilo Sato: "Parallel Change", 13 May 2014, <https://martinfowler.com/bliki/ParallelChange.html>

Signe, the swimming pool, its pump and the assistant's change are invented. The logs are real, from our practice server.
