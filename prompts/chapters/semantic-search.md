# Semantic search: searching by meaning

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can build a search that finds fitting notes without the exact word, and measure its benefit.
- **Prerequisites:** chapters @understanding-ai and @databases. Start with your state from chapter @secure-programs, without its folder `parts/`. You need Go, Rust with a C compiler, Python 3.12 or newer, `make`, `llama-server` from chapter @understanding-ai, 1 GB of free memory and 600 MB on the disk.
- **Why it matters:** Alone: a small search of your own is often enough and keeps the notes at home. With AI: an assistant finds only what a good search delivers.
- **Languages:** Python leads (`embed/`, measuring). Rust compares the vectors, tied into the service in Go through cgo.
- **Aimee:** before: words only, 0 of 20 whole questions. After: `embed/service.py`, table `vectors`, the ways `words`, `meaning` and `both`, related notes on the page of a note, and a deletion that also reaches the vectors and the bytes in the file.
- **People:** Doug Cutting.
- **Security Book:** `data-protection`: what counts as personal data without a name, and a plan for deleting. In the last section.
- **Box "Tested with":** Ubuntu 26.04 LTS, Go, Rust, Python, llama.cpp 8681, Granite Embedding 278M Multilingual, 29 December 2026; `servers.py` with stand-ins, 31 December 2026. Not run: more than 3,040 notes. On 1 January 2027, the tests also passed on macOS and Windows, with small programs in place of the models.

## Opening scene
Marit at the tram stop looks for the place with the terrace by the water. The note says neither terrace nor water. The summary returns to it.

## Outline and content
- The place with the terrace: when words are not enough
  0 of 20 from chapter @scoping, and the goal of 15.
- Embeddings: text as a row of numbers
  Where the similarity comes from (Mikolov). Fetch the model, start the two servers, look at a vector.
  - Three programs
    Commit, branch, copy, look. "What changed". A table of what runs where, with port and memory. `servers.py` starts the servers and stops them. Its ports come from the settings of Aimee, and its test sets them.
- Similarity: near means alike
  The figure, cosine similarity, three languages, and the counter-example with "not" and "inside".
- Cut documents into pieces
  Measure how a vector is diluted. The cut at sentences. The table for the vectors.
  - Where the vectors live
- Vector index: find neighbors quickly
  Python, Go, Rust measured. A small index with cells, and what it misses. Why Aimee has none.
  - Do not compare with all of them
- Hybrid search: words and meaning together
  The showpiece hangs on a question mark. Where the meaning loses. Joining by places. Related notes.
- Precision and recall: measure how good it is
  The table for the twenty questions, ten new questions, 3,000 parcels. The mixture is not better everywhere.
  - Twenty questions are few
- Personal data, and deleting for real: note, index, embeddings
  Personal data without a name. A table of all places. The race with the model. The bytes in the file, before and after.
  - Where the note is
  - The file remembers
- Exercise: twenty questions, and one note that has to go

## Figures
- `meaning.svg`: real vectors of eighteen notes and one question on a plane, because similarity as distance is clear at once. Caption: "Real vectors, pressed from 768 directions into the two in which these notes differ most. Nobody told the model which notes are recipes."

## Exercise
- Part A: ten questions of your own, with a bet (20 minutes)
- Part B: change one number and judge the difference (20 minutes)
- Part C: delete a note and prove it (20 minutes)
- Part D: should Aimee store questions? (20 minutes)
- Last line of the exercise: a note about what surprised the reader, into their own folder of notes. @one-weekend searches them.

## Take care
- Report where the meaning loses. The hybrid search puts a right note first less often than the meaning alone in the small collection.
- `counted` was chosen after seeing the twenty questions. The ten new ones in `parts/fresh.tsv` were written afterwards.
- Until the line "Learned: 40 notes" appears, the search by meaning knows only some notes.
- Similar is not the same as right.
- Lucene was written in late 1997 and early 1998 and given away in April 2000. 1999 is wrong.
- Backups belong to chapter @operations.

## New terms
embedding (Embedding), vector (Vektor), similarity measure (Ähnlichkeitsmaß), vector index (Vektorindex), hybrid search (Hybride Suche), precision (Genauigkeit), recall (Trefferquote), personal data (Personenbezogene Daten)

## Sources
- Tomas Mikolov, Kai Chen, Greg Corrado, Jeffrey Dean: "Efficient Estimation of Word Representations in Vector Space", 2013, <https://arxiv.org/abs/1301.3781>
- Docker Hub, "ai/granite-embedding-multilingual", <https://hub.docker.com/r/ai/granite-embedding-multilingual>; IBM Research: "Granite Embedding Models", 2025, <https://arxiv.org/abs/2502.20204>
- Yu. A. Malkov, D. A. Yashunin: "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs", 2016, <https://arxiv.org/abs/1603.09320>
- Gordon V. Cormack, Charles L. A. Clarke, Stefan Büttcher: "Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods", SIGIR 2009, <https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf>
- Jakarta Lucene, "Who We Are", the early page of the project, in a copy at Stanford, <https://web.stanford.edu/class/cs276a/projects/docs/lucene/whoweare.html>
- Elastic: "Celebrating Lucene", <https://www.elastic.co/celebrating-lucene>
- Stephen Robertson: "On the history of evaluation in IR", Journal of Information Science, 2008, preprint, <https://www.staff.city.ac.uk/~sbrp622/papers/JIS_history_preprint.pdf>
- Regulation (EU) 2016/679 (General Data Protection Regulation), article 4, <https://gdpr-info.eu/art-4/>
- John X. Morris, Volodymyr Kuleshov, Vitaly Shmatikov, Alexander M. Rush: "Text Embeddings Reveal (Almost) As Much As Text", EMNLP 2023, <https://aclanthology.org/2023.emnlp-main.765>
- Regulation (EU) 2016/679, article 17, <https://gdpr-info.eu/art-17/>
- SQLite, "Pragma statements", sections "secure_delete" and "wal_checkpoint", <https://www.sqlite.org/pragma.html>, read in Ubuntu's package `sqlite3-doc`
