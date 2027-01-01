# Information: make it smaller, keep it correct

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can measure how much information is in a text, make a file smaller without losing anything, and notice and repair errors that happen on the way.
- **Prerequisites:** chapters @numbers-and-text and @algorithms. You need only Python.
- **Why it matters:** Alone: backups, downloads and web pages all go through these methods. With AI: it may promise a method that packs everything.
- **Languages:** Python alone.
- **Aimee:** unchanged.
- **People:** Claude Shannon, David Huffman, Jacob Ziv and Abraham Lempel, Phil Katz, Richard Hamming.
- **Security Book:** `cryptography`: a hash shows that something changed, a signature shows who it comes from; in "Checksums".
- **Box "Tested with":** Ubuntu 26.04 LTS, Python 3.14.4, zlib 1.3.1. On 1 January 2027, the tests also passed on macOS and Windows.

## Opening scene
Solveig gets the log of a weather hut by a slow and disturbed radio: 860 centimeters of snow in place of 160. The chapter makes the log shorter and then safe, and the summary returns to it.

## Outline and content
- Too long, and sometimes wrong: a message by radio
  Two wishes that pull in opposite directions.
- How much information is in a message?
  Shannon 1948. News in bits, entropy, `surprise.py`. Characters alone, and characters after others.
- Huffman coding: short codes for frequent characters
  No code begins another. Joining the two rarest groups with the priority queue of chapter @data-structures. Greedy, and here it is proved right. The table of codes must travel too.
- Say it once: repetition
  Ziv and Lempel 1977. `longest`, `pack`, `unpack`, a pointer into the text that is just produced.
- ZIP, gzip and their limits
  Deflate by Phil Katz. The log, noise, zeros, packed twice. Why no method can shrink everything.
  - Without loss, and with it
    JPEG and MP3 in words.
  - A small file can be a trap
    A zip bomb, and `unpack_at_most`.
- Checksums: notice that something is wrong
  Parity, sum, CRC on the same line. None helps against a person.
- Hamming code: repair the wrong bit
  The weekend of 1947. Three checks whose numbers add up to the place. Two errors as the counter-check. ECC memory and QR codes in words.
- First smaller, then protected: the order matters
  `radio.py` in three ways, and 40 runs on three lines. Encryption comes in between.
- Exercise: pack, damage, repair
  See below.

## Figures
- `huffman-tree.svg`: the tree for "banana bread". Caption: "The way from the top to a character is its code. All characters stand at the ends of the branches, so no code can be the beginning of another."
- `hamming.svg`: which check watches which of the seven places, with place 5 wrong. Caption: "Every place belongs to another combination of checks. So the checks that fail name the place, simply by adding their numbers."

## Exercise
- Part A: predict the size (15 minutes)
- Part B: the smallest message (10 minutes)
- Part C: only one letter (15 minutes)
- Part D: a long crackle (30 minutes)

## Take care
- Ralf wished for this chapter on 30 December 2026, from the list of people in the notebook.
- `hut.txt` is fixed. All numbers in the text belong to it.
- Sizes from `zlib` differ a little between versions, so `test.py` compares them roughly.
- A Hamming code repairs one error in a block and makes two errors worse. Say so.
- The original of Huffman's paper is a scan; the story of the term paper and the statement that the paper contains the proof come from Inna Pivkina's teaching material, which prints excerpts.

## New terms
information (Information), entropy (Entropie), lossless compression (Verlustfreie Kompression), lossy compression (Verlustbehaftete Kompression), Huffman coding (Huffman-Kodierung), parity bit (Paritätsbit), checksum (Prüfsumme), error correction (Fehlerkorrektur)

## Sources
- Claude E. Shannon: "A Mathematical Theory of Communication", Bell System Technical Journal 27, 1948, reprint, <https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf>
- David A. Huffman: "A Method for the Construction of Minimum-Redundancy Codes", Proceedings of the IRE, September 1952, pages 1098 to 1101, <https://www.csd.uoc.gr/~hy474/bibliography/Huffman.pdf>
- Inna Pivkina, New Mexico State University: "Discovery of Huffman Codes", with excerpts from the paper, <https://www.cs.nmsu.edu/historical-projects/Projects/18920140825Huffman.pdf>
- Jacob Ziv, Abraham Lempel: "A Universal Algorithm for Sequential Data Compression", IEEE Transactions on Information Theory, volume 23, number 3, May 1977, <https://archive.air.cit.tum.de/pub/Main/TeachingSs2006EinfuehrungInformatik2/lz77.pdf>
- L. Peter Deutsch: RFC 1951, "DEFLATE Compressed Data Format Specification version 1.3", May 1996, <https://www.rfc-editor.org/rfc/rfc1951.txt>
- Python documentation, "zipfile: Work with ZIP archives", section "Decompression pitfalls", <https://docs.python.org/3/library/zipfile.html>
- Python documentation, "zlib: Compression compatible with gzip", <https://docs.python.org/3/library/zlib.html>
- IEEE Computer Society, Computer Pioneers, "Richard Wesley Hamming", <https://history.computer.org/pioneers/hamming.html>
- Richard W. Hamming: "Error Detecting and Error Correcting Codes", Bell System Technical Journal 29, number 2, April 1950, <https://zoo.cs.yale.edu/classes/cs323/doc/Hamming.pdf>
- Keyence, "What is a QR code?", <https://www.keyence.com/ss/products/auto_id/codereader/basic_2d/qr.jsp>
