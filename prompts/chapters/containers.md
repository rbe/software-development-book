# Containers: it runs the same everywhere

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can pack a program and its environment into an image that runs the same on another machine.
- **Prerequisites:** chapters @operating-system and @login. Start with your state from chapter @ai-agents. For answers to questions, you also need the two models from chapters @semantic-search and @answers-with-sources.
- **Why it matters:** Alone: the environment is written down and does not have to stay in your head. With AI: an agent gets a room in which it can break nothing important.
- **Languages:** all three. Python for the smallest image, Go and Rust in the image of `aimeed`.
- **Aimee:** before: the state of chapter @ai-agents. After: the settings `AIMEE_LISTEN` and `AIMEE_EMBED_LISTEN`, `Containerfile`, `embed/Containerfile`, `llama/Containerfile`, `.containerignore`, `compose.yaml`, `env.example`, decision record 8. `parts/` is only for this chapter.
- **Security Book:** `confining-services`: running containers safely, in the section on what a container is not; `kubernetes`: many containers, one cluster, at the end of the last section.
- **Box "Tested with":** Podman 5.7.0 on Ubuntu 26.04 as a normal user, and Podman 4.9.3 on Ubuntu 24.04 as the other computer. Not tried out: Docker itself, macOS, a registry on the Internet, a Kubernetes cluster. On 1 January 2027, the tests also passed on Windows, in Ubuntu under WSL.

## Opening scene
Ilka is the prompter of a theater group. An hour before the premiere, `aimeed` does not start on the older computer behind the stage, because of `GLIBC_2.39`. The summary returns to it.

## Outline and content
- It worked yesterday: why the environment matters
  A real message under Ubuntu 22.04. What Aimee expects of its environment, as a table.
  - Install Podman (on Windows better in Ubuntu under WSL, because the later chapters need a Linux shell)
- What a container is, and what it is not
  Another system, the same kernel, one process. Namespaces and control groups in one sentence each. Hykes and Docker 2013, the Open Container Initiative 2015.
  - What it is not
- Write the Containerfile
  Commit, branch, copy, look, and the table "What changed". Then the Python service first, because it is the smallest. The trap with `127.0.0.1`, and publishing with an address.
  - Stop when somebody asks
    The first process of a container ignores `SIGTERM` without a handler. `STOPSIGNAL SIGINT`.
  - What does not get in
    A list of what is allowed, and Docker's other file name.
- Image layers and size
  Order and cache, three stages, the figure.
  - Why Python is not small
  - Deleted is not gone
    `parts/leak`, faulty on purpose. How a container gets a secret instead.
- Volumes: data lives outside
  Volume and bind mount, the proof with a second container, the counter-check without the volume. Rights and the time zone.
- Registries: share an image
  A registry on this computer, the same image ID on another system, tag and digest, updates.
- Several containers together
  `compose.yaml` piece by piece. SQLite needs a volume and no container. A remark says what to set if
  docker-compose is installed too (`PODMAN_COMPOSE_PROVIDER`).
  - Start all of it
  - A network without a way out
  - When one computer is not enough: orchestration
    The desired state, Kubernetes and its words beside those of Compose, why `aimeed` cannot run three times, and who needs it. Ralf wants this explained.
- Exercise: pack, delete, find it again

## Figures
- `layers.svg`: the layers of the build stage and of the delivered image, what comes from the cache, and the layer of the container. Caption: "What changes rarely goes to the bottom. From the left stack, only the finished program travels to the right."

## Exercise
- Part A: your own Aimee (25 minutes)
- Part B: delete everything (15 minutes)
- Part C: a room for an agent (15 minutes)
- Part D: on your own (40 minutes)
- At the end, one note into the reader's own Aimee about what was surprising. @one-weekend searches for it.

## Take care
- Versions in the Containerfiles age: raise them, build, and run `test.py`.
- `podman images` shows the ID of the image. The digest in the registry is another number, because `push` compresses the layers.
- `podman history` shows the layers in between by number. Docker's builder may show `<missing>`.
- Docker reads neither `Containerfile` by itself nor `.containerignore` at all.
- `parts/embed.yaml` was only started with `podman kube play`, which makes one copy whatever `replicas` says.
- Outputs depend on the machine: kernel, sizes, numbers of images.

## New terms
container (Container), container image (Container-Image), image layer (Image-Schicht), volume (Volume), registry (Registry), orchestration (Orchestrierung)

## Sources
- Podman, README, <https://github.com/containers/podman>
- Linux manual pages namespaces(7), cgroups(7) and pid_namespaces(7), <https://man7.org/linux/man-pages/man7/namespaces.7.html>, read in the source text at <https://github.com/mkerrisk/man-pages>
- Podman documentation, podman-machine(1), <https://docs.podman.io/en/latest/markdown/podman-machine.1.html>
- Solomon Hykes: "The future of Linux Containers", talk at PyCon US, 15 March 2013, <https://pyvideo.org/pycon-us-2013/the-future-of-linux-containers.html>
- Open Container Initiative: "About", <https://opencontainers.org/about/overview/>; "Image Layer Filesystem Changeset", <https://github.com/opencontainers/image-spec/blob/main/layer.md>
- Docker documentation, "Docker security", <https://docs.docker.com/engine/security/>
- Docker documentation, "Port publishing and mapping", <https://docs.docker.com/engine/network/port-publishing/>
- Docker documentation, "Build context", <https://docs.docker.com/build/concepts/context/>; for Podman, containerignore(5), <https://github.com/containers/common/blob/main/docs/containerignore.5.md>
- Distroless, README, <https://github.com/GoogleContainerTools/distroless>
- Docker documentation, dockerd, "Insecure registries", <https://docs.docker.com/reference/cli/dockerd/>
- GitHub documentation, "Working with the Container registry", <https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry>
- Compose Specification, <https://github.com/compose-spec/compose-spec>
- Podman documentation, podman-compose(1), <https://docs.podman.io/en/latest/markdown/podman-compose.1.html>
- Kubernetes documentation, "Overview" and "Deployments", <https://kubernetes.io/docs/concepts/overview/>, read in the source text at <https://github.com/kubernetes/website>; Kubernetes Blog: "Borg: The Predecessor to Kubernetes", 23 April 2015, <https://kubernetes.io/blog/2015/04/borg-predecessor-to-kubernetes/>
