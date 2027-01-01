# Information: make it smaller, keep it correct

**Learning goal:** After this chapter you can measure how much information is in a text, make a file smaller without losing anything, and notice and repair errors that happen on the way.

**Prerequisites:** chapters @numbers-and-text and @algorithms. You need only Python.

> **Tested with:** Every program and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4 and zlib 1.3.1. Another version of zlib may pack a few bytes better or worse. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. State: December 2026.

## Too long, and sometimes wrong: a message by radio

Solveig looks after a hut in the mountains. Four times a day, a small computer up there writes down the weather, and every few weeks it sends its log down into the valley by radio. The radio is slow, it costs money for every byte, and in bad weather a character arrives wrong now and then. Last week the log said that the snow was 860 centimeters deep. Solveig called the hut's neighbor, who looked out of the window and said: 160.

So there are two wishes. The message should be shorter, and it should be right. They pull in opposite directions. To make a message shorter, you take away what is said twice. To protect it, you say something twice on purpose. This chapter does both, one after the other, and at the end the log is a fifth as long as before and survives the storm.

You will rarely write such programs yourself, because good ones exist for every language. But every photo, every ZIP file, every web page and every backup goes through them. If you know what they can and cannot do, you know why a file does not get smaller, why a damaged one is lost completely, and what is wrong with the program of an AI that promises to pack anything. Copy the programs and `hut.txt` from the folder `information` of the repository [software-development-examples](https://github.com/rbe/software-development-examples). This is how the log looks:

```text
2026-01-05 06:00 temperature -7 wind west 4 sky cloudy snow 80 cm
2026-01-05 12:00 temperature -4 wind west 5 sky cloudy snow 80 cm
2026-01-05 18:00 temperature -3 wind west 4 sky cloudy snow 80 cm
```

It has 160 lines and 10,721 bytes. Before you read on, guess: how many bytes would be enough?

## How much information is in a message?

Somebody tosses a coin and tells you the result. That is one bit of news: before, two answers were possible, and now it is one. If the coin has heads on both sides, the message "heads" tells you nothing. You knew it already. **Information** in this sense is what you could not have known before, and it can be measured.

Claude Shannon gave this idea its form in 1948, at the Bell Laboratories, in a paper about sending messages over a disturbed line. The unit in it is the *bit*, a word that Shannon took over from John Tukey. What a message means plays no role there: for the engineer, Shannon wrote, the meaning is "irrelevant" [1].

The rule: something that happens in one out of eight cases carries 3 bits, because 2 × 2 × 2 is 8. In Python, `log2(8)` gives this 3. The rarer something is, the more it tells you. For a text, calculate this for each character and take the average, in which a frequent character counts more often:

```python {file=surprise.py}
def bits_per_character(text):
    counts = Counter(text)
    bits = 0
    for count in counts.values():
        share = count / len(text)
        bits += share * log2(1 / share)
    return bits
```

`Counter` counts how often each character occurs. `share` is the part of the text that one character makes up, and `log2(1 / share)` is its news in bits. The result is called **entropy**. Predict the first three lines before you run it:

```console {os=all}
$ python3 surprise.py
always a: 0.00
a or b: 1.00
eight different: 3.00
the log: 4.56
```

A text of nothing but `a` carries no news. Two letters that are equally frequent need one bit each, eight need three. The log needs 4.56 bits for each character, and the file spends 8. So more than two fifths of the file is air.

That is the answer if you look at each character alone. But after `temperatur` you know what comes, without looking. In ordinary English, Shannon estimated, about half of the letters follow from what stands before them [1]. In our log it is much more. A program can use both kinds of predictability, and [the next section](#huffman-coding-short-codes-for-frequent-characters) and [the one after it](#say-it-once-repetition) take one each.

## Huffman coding: short codes for frequent characters

UTF-8 gives the `e` in the log eight bits, and the rare `g` as well. It would be better to give frequent characters a short code and rare ones a long one, as in Morse code, where `e` is a single dot. But there is a trap. If `e` is `0`, `a` is `1` and `t` is `01`, what does `01` say? "t" or "ea"? Morse code has pauses between the letters. A file has only 0 and 1. So no code may be the beginning of another one.

In 1951, the student David Huffman could choose between a final exam and a term paper on the best such code. Huffman took the paper, nearly gave up, and then found the solution, published in 1952 [2][3]. It starts at the bottom, with the rarest characters:

1. Make a group of each character, with its count.
2. Take the two rarest groups. Put a `0` in front of all codes in the one, and a `1` in front of all codes in the other.
3. Join them to one group, whose count is the sum of the two. Go on with step 2 until a single group is left.

```python {file=huffman.py}
def make_codes(text):
    groups = [(count, char, {char: ""}) for char, count in Counter(text).items()]
    heapq.heapify(groups)
    while len(groups) > 1:
        count1, name, group1 = heapq.heappop(groups)
        count2, _, group2 = heapq.heappop(groups)
        joined = {char: "0" + code for char, code in group1.items()}
        joined |= {char: "1" + code for char, code in group2.items()}
        heapq.heappush(groups, (count1 + count2, name, joined))
    return groups[0][2]
```

`heapq` is the priority queue from chapter @data-structures. It always hands out the smallest value, and step 2 needs exactly that, twice in each round. Each group is a tuple of its count, one of its characters as a name, and a map from its characters to their codes so far. The name decides when two counts are equal, so that the result is the same every time. `|=` adds the entries of the second map to the first.

![A tree for the text banana bread. From the root with 12 characters, 0 leads to a group of 4 and 1 to a group of 8. Below 0 stand the group of e and r, and n. Below 1 stand a group with space, d and b, and the letter a.](../images/huffman-tree.svg)
*Figure: The way from the top to a character is its code. All characters stand at the ends of the branches, so no code can be the beginning of another.*

You know this kind of algorithm from chapter @algorithms: it is greedy. It takes the two rarest groups and never looks back. With the stamps, that went wrong. Here it can be proved that the result is the best possible one, as long as every character has a fixed code of its own [3].

Reading needs no pauses. Collect bits until they are a code, write down its character, and begin again:

```python {file=huffman.py}
def decode(bits, codes):
    characters = {code: char for char, code in codes.items()}
    text = ""
    code = ""
    for bit in bits:
        code += bit
        if code in characters:
            text += characters[code]
            code = ""
    return text
```

```console {os=all}
$ python3 huffman.py
'n' 01
'a' 11
'e' 000
'r' 001
'b' 101
' ' 1000
'd' 1001
10111011101111000101001000111001 32
banana bread
the log: 10721 bytes, 6166 after coding, 4.60 bits each
```

12 characters became 32 bits, that is 4 bytes in place of 12. The bits stand here as a string of `"0"` and `"1"`, so that you can look at them; a real program packs eight into a byte. The log shrinks from 10,721 to 6,166 bytes, and its 4.60 bits per character are close to the 4.56 of the entropy. With one code per character, it cannot get below that border.

One thing is missing in our count: the receiver needs the codes too. A real file therefore begins with the table of its codes. That is why packing a file of twenty bytes usually makes it longer.

## Say it once: repetition

Every line of the log contains `temperature`. Huffman's codes make each of the 160 words shorter, and still write all of them. Would you, if you copied the log by hand? You would write "as above".

In 1977, Jacob Ziv and Abraham Lempel made this into an algorithm that needs no knowledge about the text [4]. Go through it from left to right. If the next piece has occurred before, do not write it. Write a pointer: how far back, and how long. This function looks for the longest such piece among the last thousand characters:

```python {file=repeats.py}
def longest(text, here):
    best = (0, 0)
    for start in range(max(0, here - 1000), here):
        length = 0
        while here + length < len(text) and text[start + length] == text[here + length]:
            length += 1
        if length >= best[1]:
            best = (here - start, length)
    return best
```

It tries out every place, so it is slow. Real programs find the candidates with a hash table (chapter @data-structures). Packing is now simple. A pointer needs room too, so pieces with fewer than four characters are written as they are:

```python {file=repeats.py}
def pack(text):
    parts = []
    here = 0
    while here < len(text):
        back, length = longest(text, here)
        if length < 4:
            parts.append(text[here])
            here += 1
        else:
            parts.append((back, length))
            here += length
    return parts
```

Unpacking is even simpler, and has a surprise:

```python {file=repeats.py}
def unpack(parts):
    text = ""
    for part in parts:
        if isinstance(part, str):
            text += part
        else:
            back, length = part
            for _ in range(length):
                text += text[-back]
    return text
```

What does it make of `["n", "a", (2, 6)]`: two characters written so far, and a pointer that asks for six? Decide before you look.

```console {os=all}
$ python3 repeats.py
['s', 'n', 'o', 'w', ',', ' ', (6, 16)]
nananana
the log: 10721 characters, 859 parts, 522 of them pointers
```

It works, because the loop copies one character at a time, and by the third one there are new ones to copy. So a pointer can reach into the text that it is just producing. A thousand equal characters become one character and one pointer.

Of 10,721 characters, 337 are left, and 522 pointers. The program has never heard of weather. The words that return, the date, whole ends of lines: all of it is found by comparing.

## ZIP, gzip and their limits

Put the two ideas behind each other, first the pointers, then short codes for frequent parts, and you have *Deflate*. Phil Katz designed this format for the program PKZIP. Today it is in ZIP files, in `gzip`, in PNG images and in many answers of web servers [5]. Python has it in the module `zlib`, and Go in `compress/gzip`. `sizes.py` tries it out, together with `lzma`, a slower method that looks further back:

```python {file=sizes.py}
    small = zlib.compress(data)
    assert zlib.decompress(small) == data
    print(f"{name}: {len(data)} bytes, zlib {len(small)}, lzma {len(lzma.compress(data))}")
```

The line in the middle is the proof: the result of unpacking must be the original, byte for byte. Three other inputs of the same length join the log: random bytes, zeros, and as the fourth the log that is packed already. Which one gets larger?

```console {os=all}
$ python3 sizes.py
the log: 10721 bytes, zlib 1174, lzma 1012
random bytes: 10721 bytes, zlib 10732, lzma 10784
zeros: 10721 bytes, zlib 33, lzma 112
the log, twice packed: 1174 bytes, zlib 1185, lzma 1236
```

A ninth is left of the log. How good was your guess? Random bytes get larger, and so does the file that was packed twice. Good packing removes everything predictable, and what is left looks random. There is nothing to find in it any more.

No program can make every file smaller, and you need no experiment to know it. There are 256 different files of one byte, and only one that is shorter: the empty one. If all 256 became shorter, they would all become the same, and nobody could tell which one it was. The same calculation holds for every length. When an AI or an advertisement promises a method that packs everything, you need not read the code.

### Without loss, and with it

Everything so far was **lossless compression**: you get back exactly what you put in. For text, programs and measurements, nothing else will do. With a photo or music, it is different. Nobody notices if two nearly equal shades of blue become one. **Lossy compression**, as in JPEG images or MP3 files, throws away what people hardly perceive, and gets far smaller that way. The price: what is gone is gone. If you open such an image, change it and save it again and again, it gets a little worse each time. So keep the original, and compress a copy.

### A small file can be a trap

`careful.py` packs a hundred million zeros. The result has 97,209 bytes, small enough for an email. Whoever unpacks it without thinking fills their memory or their disk. Such a file is called a *zip bomb* [6]. If your program unpacks files from other people, set a limit:

```python {file=careful.py}
def unpack_at_most(data, limit):
    unpacker = zlib.decompressobj()
    result = unpacker.decompress(data, limit)
    if unpacker.unconsumed_tail:
        raise ValueError(f"more than {limit} bytes")
    return result
```

`decompress` stops at the limit, and `unconsumed_tail` holds what it has not looked at yet. If something is left, the function refuses.

```console {os=all}
$ python3 careful.py
b'a note'
97209 bytes that want to become 100000000
refused: more than 1000000 bytes
```

> **Careful:** The size of a packed file says nothing about the size of its content. The file may even name a size, but then its sender wrote it.

## Checksums: notice that something is wrong

The log is short now. Next, the storm. A radio that crackles turns a 0 into a 1 here and there, and a disk that grows old does the same. How does the receiver notice?

By a few extra bits that depend on the rest. The simplest is the **parity bit**: it says whether the number of ones is odd or even. If one bit turns over on the way, the parity no longer fits. If two turn over, it fits again. A **checksum** is a larger number calculated from all the data. `notice.py` compares three such checks on a line that arrives right once and wrong three times:

```console {os=all}
$ python3 notice.py
temperature -7 wind west 4 | parity 1 | sum 59 | CRC a97e235c
temperature -7 wind west 5 | parity 0 | sum 60 | CRC de7913ca
temperature -7 wind west 7 | parity 1 | sum 62 | CRC 307772e6
temperature -4 wind west 7 | parity 1 | sum 59 | CRC 8dbd1e28
```

The 5 has one other bit than the 4, and the parity sees it. The 7 has two, and the parity is blind. In the last line, two digits have changed places, and even the sum of all bytes is the same. Only the third check notices everything here. *CRC*, the cyclic redundancy check, treats the whole message as one long number and takes the remainder of a special kind of division. It is made for the errors of lines and disks, and it is in ZIP files and in every packet on an Ethernet cable.

None of the three helps against a person. Whoever changes the message on purpose calculates a new CRC and sends it along. The manual of Python says so too: it is no protection against forgery [7]. For that, you need a cryptographic hash such as SHA-256, which nobody can forge to order, and a safe way to get it, or a signature (chapter @secure-programs). The chapter ["Understanding and Using Cryptography"](https://github.com/rbe/security-book/blob/main/chapters/cryptography/content/cryptography.md) of the Security Book lets you change one character in a signed invoice and watch the check fail.

| You want to know | Take |
|---|---|
| Did a line or a disk make an error? | CRC |
| Is this the file whose fingerprint I know? | SHA-256 |
| Does it come from the person I trust? | a signature |

## Hamming code: repair the wrong bit

Noticing is half the job. The hut can be asked to send again, if somebody is listening. A disk cannot be asked, and neither can a space probe that needs hours to answer.

In the 1940s, Richard Hamming worked at the Bell Laboratories with a computer made of relays. It could check itself, and when a check failed, it stopped the job. During the week, somebody then started it again. On weekends it was alone. One Monday in 1947, Hamming came back and had no results, and wondered: if the machine can find out that there is an error, why can it not find out where? [8] The answer appeared in 1950 [9].

Take four bits of data and add three parity bits, seven in all. Number the places from 1 to 7. The parity bits stand at the places 1, 2 and 4, and each watches over certain places:

![Seven places in a row. Check 1 covers the places 1, 3, 5 and 7, check 2 the places 2, 3, 6 and 7, check 4 the places 4, 5, 6 and 7. Place 5 is marked as wrong. Check 1 and check 4 fail, check 2 is fine, and 1 plus 4 is 5.](../images/hamming.svg)
*Figure: Every place belongs to another combination of checks. So the checks that fail name the place, simply by adding their numbers.*

If place 5 is wrong, checks 1 and 4 fail and check 2 does not. 1 + 4 is 5. This is no accident: 5 is `101` in binary, and check 1 watches all numbers with a one at the end, check 2 those with a one in the middle, check 4 those with a one in front.

```python {file=hamming.py}
def protect(four):
    a, b, c, d = four
    return [a ^ b ^ d, a ^ c ^ d, a, b ^ c ^ d, b, c, d]
```

`^` is *exclusive or*: 1 if the two bits differ. A chain of them gives 1 if the number of ones is odd, so it calculates a parity. The three chains stand at the places 1, 2 and 4, the data at 3, 5, 6 and 7. The search for the error is even shorter:

```python {file=hamming.py}
def wrong_place(seven):
    place = 0
    for number, bit in enumerate(seven, start=1):
        if bit == 1:
            place ^= number
    return place
```

`enumerate` hands out the bits with their numbers from 1 on. For whole numbers, `^` works on all their binary digits at once, so this loop makes the three checks together. In a message without an error, the numbers of all ones cancel out to 0. Otherwise the result is the number of the wrong place, and `repair` turns that bit over again:

```console {os=all}
$ python3 hamming.py
sent     [0, 1, 1, 0, 0, 1, 1] 0
received [0, 1, 1, 0, 1, 1, 1] 5
repaired [1, 0, 1, 1]
two wrong [1, 1, 1, 0, 1, 1, 1] 4 [1, 1, 1, 1]
```

Now the counter-check in the last line: two bits are wrong. The code names place 4, which was right, "repairs" it, and hands over `1111` in place of `1011`, without any doubt. It keeps its promise, and the promise is one error in seven bits. Every such code has a border like this, and behind the border it does harm. Add an eighth bit, a parity over all seven, and the code can at least say "two errors, I give up". Memory for servers, called *ECC memory*, works in this way with larger blocks.

You carry a stronger code in your pocket. A QR code can still be read when a part of it is dirty or torn off, between 7 and 30 percent, depending on the level that its maker chose. The method is called Reed-Solomon, and it works with whole groups of bits [10]. That is why some of these codes have a logo in the middle. It is damage, and the code repairs it.

> **Remember:** Extra bits that depend on the data are called redundancy. Compression removes the redundancy that is there by chance. **Error correction** adds redundancy that is there by plan.

## First smaller, then protected: the order matters

Back to Solveig. `radio.py` sends the log over a line that turns over one bit in 2,000, in three ways: as it is, packed, and packed with Hamming's code around it.

```python {file=radio.py}
def line(bits, chance, seed):
    """Turns each bit over with this chance."""
    random = Random(seed)
    return [bit ^ (random.random() < chance) for bit in bits]
```

The `seed` makes the chance repeatable: with the same number, the storm crackles in the same places every time. What do you expect from the second way?

```console {os=all}
$ python3 radio.py
plain: 10721 bytes sent, 47 characters wrong
packed: 1174 bytes sent, Error -3 while decompressing data: incorrect data check
packed and protected: 2054 bytes sent, all right: True
```

In the plain log, 47 characters are wrong, and you can still read the rest. The packed one is lost as a whole. Every bit in it carries much more, and pointers point to pieces that are already wrong. At least `zlib` notices, thanks to a checksum at the end of its data. The third message has 2,054 bytes, a fifth of the original, and arrives intact.

Is that luck? One run proves little. We repeated the last two ways 40 times, each time with another seed, on three lines:

| Wrong bits | Packed, arrived intact | Packed and protected, arrived intact |
|---|---|---|
| 1 in 2,000 | 0 of 40 | 38 of 40 |
| 1 in 500 | 0 of 40 | 31 of 40 |
| 1 in 100 | 0 of 40 | 0 of 40 |

So it is no promise, even on the best of the three lines: sometimes two errors hit the same seven bits. On the worst line, that happens in every message. Then you need a stronger code, or you ask for the damaged piece again, as TCP does (chapter @networking).

What about the other order, first protect, then pack? The compressor would find the redundancy that you have just added, and remove as much of it as it can. And the packed file would be as fragile as before. So: first smaller, then protected. If you also encrypt, that comes in between, because encrypted data looks random and cannot be packed.

For Aimee, all this means little work and one habit. Its notes are small. But a backup of them will be packed one day, and then one wrong bit can cost the whole archive. So a backup needs a checksum, and somebody who tries out whether it can be unpacked. Chapter @operations does that.

## Exercise: pack, damage, repair

### Part A: predict the size (15 minutes)

Choose four files of your own: a text, a program, a photo, and a ZIP file. Write down for each what share of its size you expect after packing. Then change `sizes.py` so that it reads your files. Which one surprised you?

### Part B: the smallest message (10 minutes)

Every line of the log has the words `temperature`, `wind`, `sky`, `snow` and `cm`. Write a version without them, only with the values, separated by spaces. Predict the size before and after packing. What did you save, and what did you lose?

### Part C: only one letter (15 minutes)

Let `huffman.py` encode and decode the text `aaaa`. What comes back? Find out why, and repair it.

### Part D: a long crackle (30 minutes)

Lightning does not turn over single bits. It destroys thirty in a row. Protect 400 bits with `protect_all` and turn over 30 neighbors: the repair fails. Find a way to send the same bits in another order, so that Hamming's code can repair such damage, without a single extra bit.

<details>
<summary>Hints for the solution</summary>

**Part A.** Text and programs often shrink to a third or less. Photos in JPEG format and ZIP files stay as they are or grow a little, because they are packed already.

**Part B.** Unpacked, our version loses more than two fifths, from 10,721 to 6,081 bytes. Packed, only a sixth, from 1,174 to 985, because the words cost almost nothing after the first line: each one is part of a pointer. In return, nobody can read the log any more without an explanation. So names in a file are cheap if it gets packed anyway.

**Part C.** You get an empty text. With a single group, the loop never runs, and the code of `a` stays empty: four times nothing is nothing. One bit per character is needed after all, because the receiver must be able to count them:

```python {file=one_letter.py}
def safe_codes(text):
    codes = make_codes(text)
    if len(codes) == 1:
        return {char: "0" for char in codes}
    return codes
```

The empty text is the next case. `make_codes("")` ends with an `IndexError`. Decide what should happen there.

**Part D.** Send first the first bit of every block, then the second of every block, and so on. The receiver puts them back in order. 30 neighbors now belong to 30 different blocks, and each block has only one error:

```python {file=spread.py}
def spread(bits):
    return [bits[i] for place in range(7) for i in range(place, len(bits), 7)]
```

This is called *interleaving*. With 100 blocks, it holds up to 100 bits in a row. One more, and a block is hit twice.

</details>

### How to check your solution

- For every file and every text: unpacked again, it is equal to the original, checked with `assert` and not by eye.
- Part C: `safe_codes` gives `aaaa` back, and `banana bread` still works.
- Part D: `spread.py` prints `in order: False` and `spread: True`. The first line is the counter-check: without spreading, the same damage must do harm.
- Ask an AI for a function that "always makes a string shorter, without loss". Test what you get with random bytes. Does it say that this is impossible, or does it write something?

## Summary

- Information is what the receiver could not have known. Entropy measures it in bits per character, and no code with one fixed pattern per character gets below it.
- Huffman coding gives frequent characters short codes. Pointers to earlier pieces replace repetition. ZIP and gzip use both.
- No lossless method makes every file smaller. What is packed, encrypted or random stays as it is. Lossy methods throw something away for good.
- Set a limit before you unpack something from other people.
- A checksum notices errors, a Hamming code repairs one wrong bit in each block. Neither protects against a person who forges.
- First pack, then encrypt if you want, then protect.

The hut now sends 2,054 bytes. Solveig has added one more rule on the receiving end: a snow depth that jumps by more than a meter in six hours is not believed. No code can know that, because it does not know what snow is.

### Review questions

1. A file has 1,000 characters, and all of them are `x`. How much information is in it, and what does the receiver still need to know?
2. Why may no Huffman code be the beginning of another one?
3. You pack a ZIP file again to save space. What happens?
4. A message arrives with the right CRC. What do you know, and what do you not know?
5. In a Hamming block, checks 2 and 4 fail. Which place do you turn over?
6. Why does one wrong bit do more harm in a packed file than in a plain one?

<details>
<summary>Answers</summary>

1. The entropy is 0 bits per character. The receiver still needs the character and the number: "a thousand times x".
2. The receiver reads bit by bit, without pauses. If one code began another, it could not know whether a character has ended.
3. It usually gets a few bytes larger. Packed data has no repetition and no frequent patterns left.
4. A disturbance has very probably not changed it. You do not know whether somebody forged it, because anybody can calculate a new CRC.
5. Place 6, because 2 + 4 is 6.
6. Each bit carries more, later pieces point to earlier ones, and after a wrong code the borders between the codes are lost.

</details>

### New terms

information, entropy, lossless compression, lossy compression, Huffman coding, parity bit, checksum, error correction. Short explanations are in the glossary (chapter @glossary).

### What comes next

`surprise.py` has a loop that adds up bits in a variable. Many programmers would write the same calculation as one line, with `sum` and a condition. Both are right, and they come from two different ways of thinking. Chapter @styles gives these ways their names and writes Aimee's search in four of them.

## Sources {-}

1. Claude E. Shannon: "A Mathematical Theory of Communication", Bell System Technical Journal 27, 1948, reprint, <https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf>
2. David A. Huffman: "A Method for the Construction of Minimum-Redundancy Codes", Proceedings of the IRE, September 1952, pages 1098 to 1101, <https://www.csd.uoc.gr/~hy474/bibliography/Huffman.pdf>
3. Inna Pivkina, New Mexico State University: "Discovery of Huffman Codes", with excerpts from the paper, <https://www.cs.nmsu.edu/historical-projects/Projects/18920140825Huffman.pdf>
4. Jacob Ziv, Abraham Lempel: "A Universal Algorithm for Sequential Data Compression", IEEE Transactions on Information Theory, volume 23, number 3, May 1977, <https://archive.air.cit.tum.de/pub/Main/TeachingSs2006EinfuehrungInformatik2/lz77.pdf>
5. L. Peter Deutsch: RFC 1951, "DEFLATE Compressed Data Format Specification version 1.3", May 1996, <https://www.rfc-editor.org/rfc/rfc1951.txt>
6. Python documentation, "zipfile: Work with ZIP archives", section "Decompression pitfalls", <https://docs.python.org/3/library/zipfile.html>
7. Python documentation, "zlib: Compression compatible with gzip", <https://docs.python.org/3/library/zlib.html>
8. IEEE Computer Society, Computer Pioneers, "Richard Wesley Hamming", <https://history.computer.org/pioneers/hamming.html>
9. Richard W. Hamming: "Error Detecting and Error Correcting Codes", Bell System Technical Journal 29, number 2, April 1950, <https://zoo.cs.yale.edu/classes/cs323/doc/Hamming.pdf>
10. Keyence, "What is a QR code?", <https://www.keyence.com/ss/products/auto_id/codereader/basic_2d/qr.jsp>

Solveig, the hut and its weather are invented.
