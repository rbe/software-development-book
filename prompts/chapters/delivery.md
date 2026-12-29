# Continuous delivery: from commit to user

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can have every change tested and delivered automatically, and take back a bad one.
- **Prerequisites:** chapters @versions, @first-tests and @cloud. Start with your state from chapter @cloud, with the practice server running and Aimee on it.
- **Why it matters:** Alone: the pipeline forgets no step, not even at midnight. With AI: every change goes through the same check, no matter who wrote it.
- **Languages:** all three in one pipeline (`make check`). Go leads (`feature`, `/health`), shell for the steps, one YAML file.
- **Aimee:** before: the state of chapter @cloud. After: every accepted change reaches Aimee by itself. `delivery/` (`image.sh`, `deliver.sh`, `receive.sh`, `server.sh`), `.gitea/workflows/deliver.yaml`, `make check`, package `feature` with the flag `latest`, `/health` and `aimeed health`, `pipeline/` (Git server and runner for practice), decision record 10. `parts/` holds four patches for practice and is not carried over.
- **Security Book:** `running-pf`: the three questions before a change. `keys-and-certificates`: a register of keys.
- **Provider:** none is named for the exercises. The steps are scripts, the service only calls them. Forgejo and GitHub Actions appear in a table, from their documentation.
- **Infrastructure as code:** plain files and `server.sh` (look, then apply), because there is one server and no provider. OpenTofu is explained and not used.
- **Box "Tested with":** Podman 5.7.0, podman-compose 1.5.0, Git 2.53.0, Gitea 29.0.0 with runner 6.2.1 on Ubuntu 26.04, all in containers. Not tried out: a real server, Forgejo, GitHub Actions, OpenTofu, macOS, Windows.

## Opening scene
Signe looks after the pumps of a village swimming pool. On Friday at five, one corrected word goes to the server by hand, without the tests, and takes Thursday's half-finished login along. On Saturday, nobody can log in. The summary returns to it.

## Outline and content
- Friday, 5 p.m.: why delivery by hand goes wrong
  The scene, and why the same gate for everybody helps alone and with AI.
- Continuous integration: every change is tested
  Merge daily, repair `main` first, stay fast. One command: `make check`.
- The pipeline
  Delivery and deployment. The figure.
  - One image, named after its commit
    `image.sh`, the version in `/health`, the trial run.
  - The server lets in three commands
    `receive.sh`: load, release, back.
  - Secrets in the pipeline
    An own key that starts one script, the server's key in Git, masking and its limits, the register of keys.
  - Twenty lines of YAML
    The workflow, an action pinned to a commit, `deliver.sh` with the proof from outside.
  - Another service, the same steps
    What differs with Forgejo and GitHub Actions.
- Infrastructure as code
  Drift, look and apply, OpenTofu, why a human does this step.
- Feature flags: deliver step by step
  The flag `latest`, on for one user first. Unknown names are ignored. Flags need an end.
- Rollback: the way back
  Three questions before the change.
  - If the new version does not start
    The server returns by itself: `parts/titles.patch`.
  - If it runs, and is wrong
    `parts/delivered.patch`: back, revert, test.
  - What the visitors notice
    `lb_try_duration` with proof and counter-check.
- When the database changes too
  `parts/migration.patch` closes the way back. Expand and contract.
- Exercise: stopped, and taken back

## Figures
- `pipeline.svg`: five stations from commit to visitor, what stops a change at each, and the way back. Caption: "Four stations can stop a change by themselves. For everything that gets past them, there is the way back."

## Exercise
- Part A: a change that is stopped (20 minutes)
- Part B: a change that is delivered and taken back (30 minutes)
- Part C: the switch (15 minutes)
- Part D: on your own (45 minutes)

## Take care
- Who may push can use the secrets. Say it plainly, and do not call the masking a protection.
- The container must not inherit the lock of `receive.sh` (`9>&-`), or the second delivery hangs.
- A delivered migration never leaves the list again, not even with `git revert`.
- The numbers of `actions/checkout`, Gitea and its runner get old: raise them together and run the pipeline once.
- The list of software on GitHub's runners changes every few weeks. Read it again before a release.

## New terms
continuous integration (Kontinuierliche Integration), continuous delivery (Kontinuierliche Auslieferung), pipeline (Pipeline), infrastructure as code (Infrastruktur als Code), rollback (Rücknahme), feature flag (Funktionsschalter)

## Sources
- Martin Fowler: "Continuous Integration", version of 18 January 2024, <https://martinfowler.com/articles/continuousIntegration.html>
- Martin Fowler: "Continuous Delivery", 30 May 2013, <https://martinfowler.com/bliki/ContinuousDelivery.html>
- GitHub documentation, "Secure use reference", <https://docs.github.com/en/actions/reference/security/secure-use>
- Forgejo documentation, "Forgejo Actions", <https://forgejo.org/docs/latest/user/actions/overview/>
- GitHub, list of the software on the runner Ubuntu 26.04, image of 14 December 2026, <https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2604-Readme.md>
- OpenTofu, "Frequently asked questions", <https://opentofu.org/faq/>
- OpenTofu documentation, "The Core OpenTofu Workflow", <https://opentofu.org/docs/intro/core-workflow/>
- OpenTofu documentation, "Purpose of OpenTofu State", <https://opentofu.org/docs/language/state/purpose/>
- Pete Hodgson: "Feature Toggles (aka Feature Flags)", 9 October 2017, <https://martinfowler.com/articles/feature-toggles.html>
- Caddy documentation, directive `reverse_proxy`, <https://caddyserver.com/docs/caddyfile/directives/reverse_proxy>, read in the source text at <https://github.com/caddyserver/website>
- Danilo Sato: "Parallel Change", 13 May 2014, <https://martinfowler.com/bliki/ParallelChange.html>
