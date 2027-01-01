# Understanding the cloud

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can choose fitting cloud services for a project and estimate the monthly cost beforehand.
- **Prerequisites:** chapters @containers and @networking. Start with your state from chapter @containers. An account with a provider is not needed: everything can be rehearsed on your own computer.
- **Why it matters:** Alone: you rent the night shift of a whole team, and get the bill too. With AI: a generated setup can be expensive or open without anyone noticing.
- **Languages:** Go leads (`aimee-bill`, `parts/load.go`, Caddy is written in it). Python for the function without a server.
- **Aimee:** before: the state of chapter @containers. After: in public behind Caddy, with the invented collection and without models (search by words, no questions), and the reader's own Aimee at home can be reached through a tunnel: `public.yaml`, `public.env.example`, `front/Caddyfile`, `prepare.sh`, `function/look.py`, `cmd/aimee-bill`, `prices/`, `rehearsal/`, decision record 9. `aimeed` is unchanged. `parts/` is only for this chapter.
- **Security Book:** `office-cloud`: who does what, with managed services; `rented-servers`: what is different from a server of your own, when preparing the server; `central-login`: separate accounts for administration and daily work, with the permissions; `vpn`: all steps of WireGuard, in the section on reaching Aimee at home.
- **Provider:** none is named for the exercises (decided by Ralf on 29 December 2026). AWS and Google appear as examples from their documentation. Prices are invented, in taler.
- **Box "Tested with":** Podman 5.7.0 on Ubuntu 26.04, with a container as the rented server and Pebble as the authority. The tunnels: OpenSSH 10.2 and `wireguard-go` between three network namespaces on one computer, 31 December 2026. Not tried out: a router at home, a telephone, a real bill, a console, a region, real DNS, a public certificate, a restart of the server, macOS. On 1 January 2027, the tests also passed on Windows, in Ubuntu under WSL.

## Opening scene
Fenna keeps bees and stands in front of hive 7, 40 kilometers from home. The answer is in Aimee, and Aimee is on a closed laptop in the kitchen. The summary returns to it.

## Outline and content
- Somebody else's computer: what the cloud is
  What the public Aimee can do and what it cannot (no models). The definition of NIST in plain words. A table that translates between a need and the words in a console.
- Servers, managed services, serverless
  The figure, the three terms.
  - A function without a server
    `look.py` as a plain handler, `count.py` forgets, cold start.
- Run Aimee in public
  Commit, branch, copy, look, and the table "What changed". The rehearsal, SSH.
  - Prepare the server
  - A program in front
    Caddy, ACME, Pebble. Aimee has no port of its own.
  - Bring it there
    The image through SSH, proof and counter-check from outside, DNS and the staging address for the real server.
- Reach it without making it public
  The reader's own Aimee, with notes and models, stays at home. `ssh -R` from home, `ssh -L` from the road, and why both ends use port 8080: the check of the address. Counter-check from outside.
  - A network of your own: WireGuard
    One file with keys, `AIMEE_LISTEN` and `AIMEE_ADDRESS`, a table with the price of both ways, the lost telephone.
- A managed database
  What the provider does and what stays. Encryption that quietly is not there. Why Aimee stays with SQLite.
- Accounts and permissions: who may do what
  Who may do what, as a table. A key that can start one command.
- Scaling
  Vertical and horizontal, a measurement with one and two processors, and why it does not prove Amdahl's law: the visitors ran on the same computer.
- Estimate the bill, set a limit
  Usual and worst month, `aimee-bill`, two invented price lists.
  - How to find the real prices
  - An alarm is not a limit
- Regions: where the data lies
  Distance and law, and all the places where a note can lie.
- Vendor lock-in: moving out again
  What is easy and what is hard to take along, the Data Act, the volume as a file.
  - A checklist for choosing
- Exercise: in public, and gone again

## Figures
- `who-does-what.svg`: five layers on your own computer, a rented server, a managed service and a function, and what you pay for. Caption: "The upper line is blue everywhere. No provider takes your accounts and your data off your hands."

## Exercise
- Part A: your own rehearsal, and the tunnel home (55 minutes)
- Part B: the limit (20 minutes)
- Part C: delete everything (20 minutes)
- Part D: on your own (30 minutes)
- At the end, one note into the reader's own Aimee about what was surprising.

## Take care
- The tunnel must end at the port that stands in `AIMEE_ADDRESS`. Never weaken `guard` for it.
- With the SSH tunnel, whoever controls the server can read along, because both connections end there. Say it.
- The practice server runs with `privileged`. Only with Podman as a normal user.
- podman-compose 1.5.0 does not read `COMPOSE_FILE` from `.env`, so `public.yaml` stands alone and is called `compose.yaml` on the server.
- `podman-restart.service` starts only containers with the policy `always`, not `unless-stopped`.
- `podman volume import` into a new volume leaves the folder with root. Start `aimeed` once first, then import.
- The certificate of Pebble's own address ends on 3 October 2027. Raise its version before.
- Google's caps and AWS's budgets change: read both pages again before a release.

## New terms
cloud (Cloud), infrastructure as a service (Infrastruktur als Dienst), managed service (Verwalteter Dienst), serverless (Serverless), tunnel (Tunnel), virtual private network (Virtuelles privates Netz), scaling (Skalierung), region (Region), vendor lock-in (Anbieterbindung)

## Sources
- Peter Mell, Timothy Grance: "The NIST Definition of Cloud Computing", NIST Special Publication 800-145, September 2011, <https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf>
- Cloud Native Computing Foundation, Serverless Working Group: "CNCF Serverless Whitepaper", <https://github.com/cncf/wg-serverless/tree/master/whitepapers/serverless-overview>
- RFC 2606, "Reserved Top Level DNS Names", June 1999, <https://www.rfc-editor.org/rfc/rfc2606>
- Caddy documentation, "Automatic HTTPS", <https://caddyserver.com/docs/automatic-https>, read in the source text at <https://github.com/caddyserver/website>
- Pebble, README, <https://github.com/letsencrypt/pebble>
- Let's Encrypt, "Rate Limits", <https://letsencrypt.org/docs/rate-limits/>, and "Staging Environment", <https://letsencrypt.org/docs/staging-environment/>, read in the source text at <https://github.com/letsencrypt/website>
- OpenSSH, manual page sshd_config(5), "GatewayPorts", <https://man.openbsd.org/sshd_config.5>, read in the source text
- WireGuard, "Conceptual Overview", <https://www.wireguard.com/>
- PostgreSQL 18 documentation, libpq, parameter `sslmode`, <https://www.postgresql.org/docs/18/libpq-connect.html>, read in the source text
- OpenSSH, manual page sshd(8), "AUTHORIZED_KEYS FILE FORMAT", <https://man.openbsd.org/sshd.8>, read in the source text
- AWS documentation, "Managing your costs with AWS Budgets", <https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html>, read on 29 December 2026
- Google Cloud documentation, "Manage spend cap budgets", <https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps>, state of 16 December 2026
- AWS documentation, "AWS Regions and Availability Zones", <https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions-availability-zones.html>
- Ilya Grigorik: "High Performance Browser Networking", chapter "Primer on Latency and Bandwidth", <https://hpbn.co/primer-on-latency-and-bandwidth/>
- General Data Protection Regulation, Article 28, <https://gdpr-info.eu/art-28-gdpr/>
- General Data Protection Regulation, Article 44, <https://gdpr-info.eu/art-44-gdpr/>
- United States Code, title 18, section 2713, <https://www.law.cornell.edu/uscode/text/18/2713>
- Regulation (EU) 2023/2854 (Data Act), Article 25, <https://www.springlex.eu/en/packages/data-act/data-act-regulation/article-25/>
- Pinsent Masons, guide to the switching rules of the Data Act, <https://www.pinsentmasons.com/out-law/guides/switching-porting-rules-eu-data-act>
- AWS documentation, "Amazon EC2 instance state changes", <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html>
