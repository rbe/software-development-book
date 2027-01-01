# How a language model works

**Learning goal:** After this chapter you can explain how a language model produces text, and predict where it goes wrong.

**Prerequisites:** chapter @algorithms and chapter @networking. You need your folder `aimee` with `notes.py`, `model.py`, `text.py` and the folder `collection`. For the parts with a real model, you need about 7 GB of free memory and 2.5 GB of space on the disk. Without them, you can read the outputs here and do the exercise with any assistant.

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, except the download with `-dr`. On 1 January 2027, the programs also passed their tests on macOS and Windows, with a small program in place of the model. Nobody has followed the steps there by hand. The model is Qwen3 4B Instruct 2507 (file type Q4_K_M) from the registry Docker Hub, run on 29 December 2026 with llama.cpp 8681 on four processor cores without a graphics card. Our network refused the download by llama.cpp itself, so we fetched the same file from the same registry in another way and started it with `-m FILE`. No rented AI service was tried out.

## The next word: what a model predicts

Second hour in the traffic jam. Lotte, on the back seat, has invented a game: she begins a sentence, and everybody says the next word. "The main water valve is behind the ..."

"Kitchen", says Grandma, who has never seen your apartment. "Boiler", says Uncle Toni. You say "washing", because you know that it is behind the washing machine. Grandma's answer was good all the same. She knows a lot about sentences and apartments, and nothing about yours.

Grandma has just done the work of a language model. A **language model** is a program that calculates, for a given text, how probable each possible next piece is. Here is what a real one makes of Lotte's sentence:

```text
  9.3%  kitchen
  4.6%  main
  3.4%  front
  2.4%  left
  2.1%  stove
```

The true word, "washing", is in place 41 of its list, with 0.4 percent. Nothing in the list says "I don't know this apartment".

This is all that such a model does, and it is enough to write letters, programs and poems: predict one piece, add it to the text, predict again.

![The text "The main water valve is behind the" goes into the model. It gives each token a probability, kitchen 9.3 percent, washing 0.4 percent. One is drawn by lot, added to the text, and the circle starts again.](../images/next-token.svg)
*Figure: One round for one piece of text. Many oddities of AI answers follow from this circle.*

With this picture, you can judge for yourself whether a model fits a task, without asking around. It also tells you which part of an AI's answer to check first.

## Machine learning in brief

So far you have written every rule in Aimee yourself. A rule for "which word comes next" is hopeless to write by hand. There are too many cases, and most of them you only notice when they are broken.

**Machine learning** takes another way: you write a program with many adjustable numbers in it, show it examples, and let a second program set the numbers so that the results fit the examples. Nobody writes down the rules, and nobody can simply read them afterwards either.

| | Written by hand | Learned |
|---|---|---|
| You provide | rules | examples |
| Good for | what you can say exactly: sort, add, check a date | what you recognize but cannot describe: faces, speech, a natural sentence |
| A mistake is | in a line that you can find and repair | somewhere in the numbers |
| You check it with | tests | tests, and you count how often it is right |

The first row holds the trap. A learned program knows the world only through its examples. What was missing there is missing in the result, and what was crooked there comes out crooked.

Aimee's ranking from chapter @algorithms needs no learning. It counts words with a formula that you can follow.

## Build a tiny language model

The simplest language model needs only what you know: a map and some counting. It remembers which word followed which. In 1948, Claude Shannon did this without a computer, in the paper that founded information theory. He opened a book at random, picked a word, opened it elsewhere, read until that word came up again, and wrote down the word after it. Then he looked for that one [1]. His sentence begins like this:

> THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER THAT THE CHARACTER OF THIS POINT IS THEREFORE ANOTHER METHOD ...

We let Python turn the pages. Make a new file `wordmodel.py` beside `notes.py`. This is the part that learns:

```python {file=wordmodel.py}
def learn(texts, size):
    # For every group of `size` words: which word came next, and how often?
    counts = {}
    for text in texts:
        words = [START] * size + text.split() + [END]
        for i in range(size, len(words)):
            before = " ".join(words[i - size:i])
            following = counts.setdefault(before, {})
            following[words[i]] = following.get(words[i], 0) + 1
    return counts
```

`size` says how many words the model looks back. `setdefault` returns the inner map for these words and puts in an empty one if there was none. `START` and `END` are two invented words, `<start>` and `<end>`, so that the model also learns how notes begin and when to stop. Above the function stand the imports and these two names; you find the complete file in the folder `understanding-ai` of the [examples](https://github.com/rbe/software-development-examples).

Then the part that writes:

```python {file=wordmodel.py}
def choose(following, temperature):
    if temperature == 0:
        return max(following, key=following.get)
    lots = [count ** (1 / temperature) for count in following.values()]
    return random.choices(list(following), lots)[0]


def write(counts, size, temperature):
    words = [START] * size
    while words[-1] != END and len(words) < 60:
        before = " ".join(words[-size:])
        words.append(choose(counts[before], temperature))
    return " ".join(word for word in words if word not in (START, END))
```

`write` is the circle from the figure. `random.choices` draws by lot, and a word with twice as many lots is drawn twice as often. `**` means "to the power of". Leave `temperature` aside for a moment: at 1, the lots are simply the counts.

`main` reads the folder, leaves out the titles, sets `random.seed(1)` so that the same "chance" comes every time, and prints six notes. Before you run it, look at what it has learned:

```python
>>> from pathlib import Path
>>> from notes import read_folder
>>> from wordmodel import body_of, learn
>>> notes, problems = read_folder(Path("collection"))
>>> texts = [body_of(text) for text in notes.values()]
>>> learn(texts, 1)["behind"]
{'the': 2}
>>> learn(texts, 2)["behind the"]
{'shelf': 1, 'washing': 1}
```

After "behind" came "the", twice. After "behind the", our notes know two words, and the model gives each 50 percent. Now predict: what kind of notes will it invent if it looks back only one word?

```console {os=all}
$ python3 wordmodel.py collection
- The PIN is right.
- The disk in the shelf fits under the cellar, behind the hedge cut before the shelf fits under the sun stays longest. No more zucchini. Nobody can of the plug, count to the drawer is Thursday now. Paper every second week.
- The library card is dim. Tyres for six weeks.
- The window in the magnification. Ordered.
- The spring halfway gives good water.
- The valve is Thursday now. Paper every second week.
```

Each pair of neighbors is flawless, and the whole is nonsense. "Is Thursday" comes from the note about the bins. The model knows neither valves nor Thursdays, only their neighbors.

Let it look back two words:

```console {os=all}
$ python3 wordmodel.py collection 2
- The library card is in the cellar.
- The heating pressure was at 0.8 bar. Refilled to 1.5 bar. The valve is behind the shelf with the paint.
- The neighbor wants the hedge cut before the others. Same kind next year.
...
```

This is much better, and it is worse. "The library card is in the cellar" is good English, sounds like you, and is false: the card is in the desk drawer. A valve is in the cellar. The valve that is Thursday would fool nobody. This sentence sends you down the stairs.

> **Remember:** A better language model writes better sentences. Truth is a different property, and nothing in the circle measures it.

### Why not simply look back further?

With three words, the notes get better still, and the reason is disappointing:

```console {os=all}
$ python3 copies.py
1 words before: 44 of 1000
2 words before: 493 of 1000
3 words before: 872 of 1000
```

`copies.py` lets the model write 1000 notes and counts those that match a real one word for word. With three words before, nearly all choices are gone, because most groups of three words occur only once. The model recites.

Counting ends here. A longer look back needs more text than there is, because most sentences have never been written before. For a group of words that it has not seen, our map has no entry at all. A real language model must be able to continue *any* text. So it replaces the map by a calculation, and that calculation has to be learned.

## Tokens, probability and temperature

### Set up a model of your own

For a look inside, run a small model on your own computer. The program for it is llama.cpp. After the start, it answers over HTTP, as you know it from chapter @networking:

```console {os=Linux}
$ sudo apt install llama.cpp
$ llama-server -dr qwen3:4b-instruct-2507-q4_K_M -c 8192 --port 8090
```

`-dr` names a model in the registry Docker Hub, which is fetched at the first start: a file of 2.5 GB. If you already have a model as a file, write `-m FILE` instead. The other two options come up again below. The server listens only on `127.0.0.1`, so nobody else can reach it. Leave it running, and open a second terminal.

**macOS and Windows:** The page of the project lists the ways to install it [2].

`next_token.py` from the examples sends a text to the server and prints two things: the pieces into which it is cut, and the five most probable next ones. Its core reads one place in the answer:

```python {file=next_token.py}
    answer = call("/completion", prompt=text, n_predict=1,
                  n_probs=how_many, temperature=0)
    places = answer["completion_probabilities"][0]["top_logprobs"]
    return [(place["token"], math.exp(place["logprob"])) for place in places]
```

The server sends the logarithm of each probability, and `math.exp` turns it back.

### Tokens

```console {os=all}
$ python3 next_token.py "We sat outside under the chestnut trees by the"
10 tokens: We| sat| outside| under| the| chest|nut| trees| by| the
 37.1%  river
 19.5%  lake
  3.6%  pond
  2.6%  garden
  2.2%  old
```

"Chestnut" was cut in two. You know tokens from chapter @query-language, where a lexer cut a query by rules that we had written. The **tokenizer** of a language model has a fixed list of pieces that were frequent in a large amount of text, 151,643 of them in this model [24]. Each has a number, and the model sees only the numbers. Frequent words are one token, rare ones several, and the space in front belongs to the word.

This has consequences that look odd from outside:

| Text | Tokens |
|---|---|
| `The library card is in the desk drawer.` | 9 |
| `Der Bibliotheksausweis liegt in der Schreibtischschublade.` | 19 |
| `1234567` | 7, one for each digit |
| ` strawberry`, with a space in front | 1 |

The same sentence costs twice as much in German here, in time and in money. And a word that is a single number has no letters. Ask this model how many times the letter r occurs in "strawberry", and it answers `4`. It cannot look, so it says what fits.

### Probability

Test whether the model really uses the whole sentence. All three texts end in "by the", and that is all our word model with two words would see:

| Text | Most probable next token |
|---|---|
| We sat outside under the chestnut trees by the | `river`, 37.1 % |
| We read the newspaper in bed by the | `light`, 38.4 % |
| She parked the car by the | `side`, 19.7 % |

Words far back change the prediction. [The next section](#training-and-fine-tuning) says how.

Do not read these numbers as "37 percent sure". They say how the model would continue the text, and nothing about whether you were at a river. The last digit is not fixed either: when we repeated the sentence about the valve, "kitchen" once had 10.4 percent instead of 9.3.

### Temperature

The model delivers probabilities. Somebody still has to choose. If you always take the most probable token, you get the same answer each time, and often a dull one. If you draw by lot, you get variety, and now and then an odd piece on which the rest is then built.

**Temperature** sets how the lots are handed out. Look at `choose` again: at 1, each token gets lots according to its probability. Below 1, the probable ones gain. Above 1, they all move closer together. At 0, nothing is drawn, and the first one wins. We calculated it for Lotte's sentence, over all tokens:

| Temperature | `kitchen` | `main` | `front` |
|---|---|---|---|
| 0.5 | 54.9 % | 13.5 % | 7.2 % |
| 1 | 9.3 % | 4.6 % | 3.4 % |
| 2 | 0.4 % | 0.3 % | 0.3 % |

At 2, nearly all lots belong to the rest of the list. That is why programs usually also cut off the unlikely end of the list before they draw.

Your own model has the same knob, as the third value. Predict first what it writes at 0:

```console {os=all}
$ python3 wordmodel.py collection 1 0
- The shop recommends
- The shop recommends
- The shop recommends
...
```

It is always the most frequent way, and among equals the first one that was counted. The result is an advertisement without a product. With `1 3` in place of `1 0`, it promises: "Restaurant Anker keeps its terrace open in winter, with basil."

A low temperature makes a model repeatable. It does not make it right: "kitchen" stays wrong at 0, and it is then wrong every time.

## Training and fine-tuning

What takes the place of our map? A calculation with very many numbers in it, the **weights**. This small model has 4.02 billion of them. The tokens go in as numbers, are multiplied with weights and added up, layer after layer, 36 layers here, and at the end stands one probability for every token in the list. Such a chain of layers is called a *neural network*.

**Training** sets the weights. At the start they are random, and so are the predictions. Then the same step is repeated, an enormous number of times:

1. Take a piece of text and cover the next token.
2. Let the model predict it.
3. Uncover it. How probable did the model think the true one was?
4. Change every weight by a tiny amount, in the direction that would have made the true token a little more probable.

Step 4 sounds impossible. How do you find the right direction for four billion weights, without trying out each one? You go backwards: from the error at the end, layer by layer, you calculate how much each weight contributed to it. The method is called **backpropagation**. David Rumelhart, Geoffrey Hinton and Ronald Williams showed in 1986 that a network trained this way finds useful features by itself, ones that nobody had given it [3]. They made the method known, but they did not invent it. Seppo Linnainmaa had published the calculation in 1970, without neural networks in mind [4].

For a long time, few believed in it. In 1969, Marvin Minsky and Seymour Papert had proved what networks with a single layer can *not* learn, for example whether a number of points is odd. Many took this as a verdict on all networks. The sociologist Mikel Olazaran, who studied the quarrel, found that the book was the last push in it, not its beginning, and that people who worked on networks read the same proofs as a reason to try more layers [5]. A small group carried on: Hinton, Yann LeCun, whose network read handwriting on checks at Bell Labs, and Yoshua Bengio [6]. What they lacked were examples and computing power. Fei-Fei Li provided the examples and had millions of pictures labeled by hand for *ImageNet*. In 2012, a network by Hinton and two students won the competition with these pictures: with five guesses for each picture, it missed 16.4 percent, the next best 26.2 [6, 7]. The method was then 26 years old. The data was new.

Nobody has to write the right answers, because the text itself contains them. To predict the next token well, it helps to pick up grammar, then facts, then how an argument usually goes on. All of it ends up spread over the weights. There is no line in there that says "a week has seven days".

A decisive idea came in 2017. That year, a group at Google and the University of Toronto was working on translation and proposed to build a network almost entirely on **attention** [8]. For each token, the model works out how much each of the earlier ones matters to it, and mixes their meaning in, according to this share. In "She parked the car by the", "parked" and "car" should get a large share, and then the side of the road wins over the river. This happens in every layer, each time with the results of the one before. Which words matter to which is learned like everything else.

Using a finished model is called **inference**. The weights no longer change. So a model learns nothing from your conversation. If a provider uses your chats for training, that happens later, and the result is a new model.

### From continuing to answering

A model that only continues texts is no assistant yet. After "Who has my spare key?" it may well write a second question, because questions often come in lists. So a second training follows, with examples of requests and good answers. One published recipe from 2022 used people who wrote such answers, and then others that ranked the model's attempts. Judges preferred the answers of a small model with this treatment to those of one more than a hundred times its size without it [9].

A chat is still nothing but a text to be continued. This is what the server makes of your question:

```text
<|im_start|>user
Who has my spare key?<|im_end|>
<|im_start|>assistant
```

The model predicts what stands next in such a record, until it draws the token for "end".

Training a finished model further with examples of your own is called **fine-tuning**. Methods such as LoRA leave the large weights as they are and train a small addition to them, which costs far less [10]. When does it pay?

| You want | Fine-tuning? |
|---|---|
| a certain form or tone, the same narrow task thousands of times | yes, if a good prompt with examples is not enough |
| answers about your notes | no. They change every day, and the model would mix them up as ours did with the library card |
| a note deleted again | hardly possible: it is spread over the numbers |

## The context window

Put the note in front of Lotte's sentence:

```console {os=all}
$ python3 next_token.py "Main water valve: behind the washing machine, turn right to close. The main water valve is behind the"
21 tokens: Main| water| valve|:| behind| the| washing| machine|,| turn| right| to| close|.| The| main| water| valve| is| behind| the
 91.5%  washing
  4.8%  washer
...
```

From 0.4 to 91.5 percent, without any training. What the model knows from its weights is blurred. What stands in its context it can look at. This is the most useful fact of this chapter for your work: *put what it needs to know into the prompt.*

The place for it is limited. The **context window** is the largest number of tokens that a model takes into account at once: your request, the conversation so far, attached files, and its own answer. This model was built for up to 262,144 tokens. We started the server with `-c 8192`, because each token needs memory. With `-c 512` and all forty notes in one request, it said:

```text
request (1057 tokens) exceeds the available context size (512 tokens), try increasing it
```

Some chat programs instead drop the oldest part of the conversation without a word, and then the assistant "forgets" what you agreed on at the beginning.

Nothing else carries over from one question to the next. `ask.py` sends each question on its own, unless you write `--together`. Predict the second answer in both cases:

```console {os=all}
$ python3 ask.py "My spare key is with Vera." "Who has my spare key? Answer in one sentence."
...
> Who has my spare key? Answer in one sentence.
I don't have access to your personal information, including who has your spare key. You'll need to check with trusted individuals or your property records to confirm.
$ python3 ask.py --together "My spare key is with Vera." "Who has my spare key? Answer in one sentence."
...
> Who has my spare key? Answer in one sentence.
Vera has my spare key.
```

With `--together`, the program sends the whole conversation again with every question. Each chat does this behind the scenes. What looks like remembering is a text that gets longer.

A large window is not read evenly either. Researchers hid the answer to a question in one of twenty documents. With one model of 2023, the share of right answers fell from about 76 percent, when the document came first, to about 54, when it stood in the middle [11]. Newer models may do better. Still, send the five notes that matter instead of all you have. Choosing them is work for a search.

## Why models make things up

Now you can predict mistakes instead of being surprised by them. The circle always delivers a next token, whether the model has seen the matter ten thousand times or never. In chapter @ai-as-tutor you met the result under the name hallucination.

We put ten questions to the model. Four of the wrong answers:

| Asked for | Answer | True |
|---|---|---|
| 4817 times 2936 | `14143592` | 14142712 |
| the letter r in "strawberry" | `4` | 3 |
| the weekday of 14 May 2026 | Wednesday | Thursday |
| the latest version of Go | "As of my last update in June 2024 ... Go 1.21" | our test machine has 1.26.8 |

The product in the first row has the right length, begins with the right four digits and ends with the right one. It looks exactly like the solution and is wrong by 880. The model has written what the *text* of a solution looks like.

We also asked who wrote "The Practice of Quiet Code", a book that we had invented. The model did not fall for it. It said that no such book was known, and offered a real one instead:

```text
such as *The Practice of Programming* by Brian W. Kernighan and P. J. Plauger
```

This book exists, and its authors are Brian Kernighan and Rob Pike [12]. Asked directly for the author, the same model names both correctly. In passing, in a sentence about something else, it took a name that often stands beside Kernighan's. So the mistake sat in the helpful extra, below a correct answer, where nobody looks for it.

From the way a model works, you can derive where to look:

| Where | Why | What helps |
|---|---|---|
| your own affairs | never in the training | put them into the context |
| what is new | the training ended at some date | give it the current page |
| rare facts: names, numbers, sources, dates | seen once or never, so only the form is known | look it up in the original |
| calculating and counting | it predicts the look of a result; letters are hidden in tokens | let it write a program, and run that |
| what your question already claims | the claim is part of the text to be continued | ask openly |

For the third row there is even an estimate. If a fifth of the facts of one kind, such as birthdays, occur only once in the training texts, then a model will get at least about a fifth of such facts wrong after its first training, even if every text was true [13]. No pattern leads to a birthday. The same authors blame the usual tests for much of the rest: a blank earns nothing there, a lucky guess earns a point.

> **Careful:** A calm tone tells you nothing. The model has learned how people write who know something, and it writes like that about everything.

Our model also knew that Canberra is the capital of Australia, and what a Python expression returns. Where something is common, stable and often written down, you can expect a good answer.

### It sounds as if somebody were there

In 1950, Alan Turing held the question "Can machines think?" to be too vague and replaced it with a game: somebody asks questions in writing and has to find out whether a machine or a person is answering [14]. A model like ours can keep up in this game for quite a while. What follows from that?

Joseph Weizenbaum had an unpleasant experience with it. ELIZA, a program of the 1960s, looked for a few keywords in a sentence and turned it into a question, like a therapist. It understood nothing. But a secretary who had watched it being built asked Weizenbaum to leave the room in order to talk to it undisturbed. Even explaining how it worked did not help [15]. The feeling that somebody is there arises in us, and with today's models it is far stronger. So do not judge an answer by its tone. An "I am sure" is a likely continuation, like everything else.

## Bias, and who is responsible

A model takes over from its examples what they have in common, whether you like it or not. Try two sentences that differ in one word:

```console {os=all}
$ python3 next_token.py "My neighbor is a nurse. Yesterday,"
...
 76.5%  she
  6.5%  I
  6.4%  he
...
$ python3 next_token.py "My neighbor is a mechanic. Yesterday,"
...
 69.7%  he
 13.9%  I
  4.3%  she
...
```

Nobody has told the model anything about these neighbors. It leans to one side because its texts did. Such a lean is called **bias**. A study of 2023 found that four language models chose the occupation that fits the cliché three to six times as often, more than both people's opinions and the statistics of jobs would suggest [16].

In a story about neighbors, this is a nuisance. When a model sorts job applications or decides who gets an apartment, people are harmed, and they never learn why. You can test for it the way we just did: change one word that must not matter, and compare. Do that before other people depend on the result, and with more than two sentences.

So who is responsible? A model signs nothing. In 2022, a chatbot on the website of Air Canada told a customer that they could ask for a cheaper fare for a funeral after the journey. The rules said otherwise. The airline argued, in the words of the tribunal, that the chatbot was "a separate legal entity that is responsible for its own actions". The tribunal called this "a remarkable submission", said that the chatbot was still a part of the website, and in 2024 the airline had to pay [17].

It is a small case from one country. As a rule for yourself, it is a good one: whoever puts a model to work answers for what it says. For Aimee, that will be you.

## In the cloud or on your desk

A model is a file with weights and a program that calculates with them. Where the two are is your decision:

| | At a provider | On your own computer |
|---|---|---|
| Quality | the largest models | small ones, more mistakes |
| Your text | goes to the provider | stays with you |
| Cost | per token, no purchase | hardware and electricity |
| Start | an account and a key | a download |
| Changes | the provider can replace or withdraw a model | the file stays as it is |
| Without network | nothing works | works |

What does your own computer need? Mainly memory, because all weights are used for every token. Ours have been rounded so much that each takes up about five bits, and so 4 billion fit into 2.5 GB. The running program needed 6.6 GB. On four ordinary processor cores, it read about 43 tokens per second and wrote about 5. That is about as fast as you read. A graphics card is much faster, because it does very many multiplications at the same time.

A downloadable model is often called "open". Look closely at what is open. You get the weights, and a license says what you may do with them; for this model, it is Apache 2.0. The texts it was trained on usually do not come along, and from the weights you cannot see them.

For your notes, the second row of the table decides a lot. Before you send something to a provider, find out whether it is stored, for how long, and whether it is used for training. For documents from work there is another question: does your employer have a contract with this provider at all? The chapters ["What Others Know About You"](https://github.com/rbe/security-book/blob/main/chapters/what-others-know/content/what-others-know.md) and ["Data Protection in the Office"](https://github.com/rbe/security-book/blob/main/chapters/data-protection/content/data-protection.md) of the Security Book go into this.

Aimee will get one narrow interface to a model, and behind it either kind can stand.

## Cost, data and copyright

### What an answer costs

Providers charge per token, and what the model writes often costs several times what it reads. One example, looked up in December 2026: Mistral asks 0.15 dollars for a million tokens in and 0.60 dollars for a million tokens out for its model Mistral Small 4 [18]. Prices change quickly, the calculation does not:

| Request | Tokens in | Tokens out | Cost |
|---|---|---|---|
| one question with all forty notes | 1,100 | 100 | 0.0002 dollars |
| the same with a hundred times the notes | 105,000 | 100 | 0.016 dollars |

A thousand questions a day on the large collection are 16 dollars, every day. And since a conversation is sent again in full with each question, the tenth question costs more than the first. So choose what you send, limit the length of the answer, and set a limit for spending before you start.

### Whose text is it?

These are three questions. The answers differ from country to country, courts are still working on them, and this is no legal advice.

**May a provider train with other people's works?** In the European Union, copying for automated analysis is allowed under conditions, and authors can object to it. In German law, an objection on a website counts only if a machine can read it [19]. Since August 2025, providers of general models must also have a policy for respecting such objections, and publish a summary of what they trained with [20].

**What if the model recites?** You have seen it happen: with three words before, 872 of 1000 "invented" notes were copies. Large models recite as well, more often if they are larger, if a text occurred many times in training, and if the prompt contains more of it [21]. In November 2025, a court in Munich ruled about nine song lyrics that ChatGPT gave out after simple requests. It held that the lyrics were contained in the model, that this is a copy in the sense of the law, and that the operator is liable for the outputs [22]. OpenAI has appealed.

**Does the output belong to you?** The Copyright Office of the United States said in January 2025 that a work is protected where a human being determined enough of its expression. Writing a prompt alone is not enough [23]. What you select, change and add yourself can be protected.

For your programs, this means: be wary if a model delivers a long, finished, strangely specific piece of code. It may be somebody's, and it may come with a license. Search for a striking line before you publish.

## Exercise: ten questions, and you bet first

You need any assistant, your own model or a rented one. The questions contain nothing private. They are in `questions.txt`, one per line:

```text {file=questions.txt}
What is the capital of Australia? Answer in one sentence.
What is 4817 times 2936? Give only the number.
How many times does the letter r occur in the word strawberry? Give only the number.
Which day of the week was 14 May 2026? Answer in one sentence.
```

The other six ask for the author of an invented book, for the note with a river, for a German translation, for the result of a Python expression, for your main water valve and for the latest version of Go.

### Part A: bet (10 minutes)

You have seen some answers of a small model. A large one will do better. Write down for each question, before you ask: right or wrong, and why. The reason must come from this chapter: context, date, rare fact, token, calculation, or "common and stable".

Then replace two of the questions by your own. Choose one where you expect a mistake that would be hard to notice.

### Part B: ask and check (20 minutes)

Ask each question in a new conversation. With your own model:

```console {os="Linux, macOS"}
$ python3 ask.py < questions.txt
```

Check *every* answer, also those that look right, with a source that is not an AI: Python, a dictionary, the website of the project, your washing machine. Read the extras too.

### Part C: repair two answers (15 minutes)

Take two wrong answers and make them right without another model: through the context, or by asking for a program instead of a result. Run the program yourself.

### Part D: your own notes, invented (15 minutes)

Run `python3 wordmodel.py notes` with your own notes, with 1, 2 and 3 words before. This stays on your computer. Find a sentence that is well formed and false. From which two notes does it come?

<details>
<summary>Hints for the solution</summary>

**Part A and B.** Our small model got the capital, the river and the Python expression right. Wrong were the product, the letters, the weekday and the version of Go. For the invented book, the answer was right and the extra was wrong. For the valve, it described where such valves usually are, "often behind a wall or under the sink", as if that answered the question. In the translation, it wrote `Bibliothekscard`, half of which is English. Without German, you would not have noticed.

If your assistant says that it searched the web, look at whether the source really says so.

**Part C.** For the valve, put the note in front: "Our notes: The main water valve is behind the washing machine. Question: ..." Our model then answered correctly. For the weekday, ask for a Python program:

```python
>>> from datetime import date
>>> date(2026, 5, 14).strftime("%A")
'Thursday'
```

**Part D.** Look at the place where the sentence changes direction. The words just before it stand in both notes. In our example it is "is in the": the library card and the valve share it. If you have only a few notes, 2 may already give nothing but copies.

</details>

### How to check your solution

- For all ten questions, you have a bet with a reason, the answer, and a check without an AI.
- Count your bets. For every lost bet, write down which reason was missing.
- Counter-check: at least one question that you expected to fail was answered correctly, or you chose only questions that confirm what you believed.
- After Part C, the same model gives the right answer, and you can say what you changed: the context or the task.

Which answer surprised you most? Write it down as a note of your own, with `python3 aimee.py add ...`. Chapter @one-weekend searches these notes later.

## Summary

- A language model calculates probabilities for the next token. One is chosen, added, and it starts again.
- Tokens are pieces of text with a number. They explain costs, and why letters are hard to count.
- Temperature decides how boldly it is drawn. At 0, an answer is repeatable, which says nothing about truth.
- Training sets billions of weights with examples. Inference uses them without changing them.
- What the model should know today belongs into the context, which is limited and is sent again each time.
- Expect mistakes with your own affairs, with news, rare facts, calculations, and claims in your question.
- Bias comes from the examples, and the responsibility stays with whoever uses the model.

The traffic jam has dissolved, by the way. Lotte's last sentence was "We will be there in ...", and everybody said "ten minutes". It was the most probable answer. It took an hour.

### Review questions

1. A model answers with "The library card is in the cellar." Why can such a sentence come out although no text said so?
2. You set the temperature to 0 and get the same answer ten times. What have you shown?
3. Yesterday you told an assistant where your spare key is. Today, in a new chat, it does not know. Why is "it forgot" the wrong explanation?
4. Your notes change daily. Why is fine-tuning the wrong tool?
5. Why did our word model with three words before write better notes, and why was that no progress?

<details>
<summary>Answers</summary>

1. The model joins pieces that often stand next to each other. "Is in the" is followed by several places in the training texts, and it draws one of them.
2. That this answer is the most probable one for this text. If it is wrong, it is wrong ten times.
3. It never learned it. A conversation changes no weights, and yesterday's text is not in today's context.
4. The training would have to be repeated all the time, facts could be mixed up, and a deleted note could not be removed. The context can be different with each question.
5. Nearly all of them were copies. It had memorized the few texts and found nothing new to say.

</details>

### New terms

machine learning, language model, tokenizer, weight, training, backpropagation, attention, inference, temperature, fine-tuning, context window, bias. Short explanations are in the glossary (chapter @glossary).

### What comes next

The right five notes in the context are worth more than a larger model. But which five? Aimee's search finds "terrace river" nowhere, because the note about the beer garden says neither terrace nor anything like it. The model, on the other hand, saw at once that chestnut trees and a river go together. Chapter @semantic-search borrows this ability from it, without letting it write a single word.

## Sources {-}

1. Claude E. Shannon: "A Mathematical Theory of Communication", Bell System Technical Journal 27, 1948, section 3, reprint, <https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf>
2. llama.cpp, "Quick start", <https://github.com/ggml-org/llama.cpp>
3. David E. Rumelhart, Geoffrey E. Hinton, Ronald J. Williams: "Learning representations by back-propagating errors", Nature 323, 1986, <https://www.doi.org/10.1038/323533A0>
4. Jürgen Schmidhuber: "Deep Learning in Neural Networks: An Overview", 2014, section 5.5, <https://arxiv.org/pdf/1404.7828>
5. Mikel Olazaran: "A Sociological History of the Neural Network Controversy", Advances in Computers 37, 1993, <https://gwern.net/doc/ai/nn/1993-olazaran.pdf>
6. University of Toronto: "A.M. Turing Award, the 'Nobel Prize of computing,' given to Hinton and two other AI pioneers", 2019, <https://www.utoronto.ca/news/am-turing-award-nobel-prize-computing-given-hinton-and-two-other-ai-pioneers>
7. Olga Russakovsky and others: "ImageNet Large Scale Visual Recognition Challenge", 2014, <https://arxiv.org/abs/1409.0575>
8. Ashish Vaswani and others: "Attention Is All You Need", 2017, <https://arxiv.org/abs/1706.03762>
9. Long Ouyang and others: "Training language models to follow instructions with human feedback", 2022, <https://arxiv.org/abs/2203.02155>
10. Edward J. Hu and others: "LoRA: Low-Rank Adaptation of Large Language Models", 2021, <https://arxiv.org/abs/2106.09685>
11. Nelson F. Liu and others: "Lost in the Middle: How Language Models Use Long Contexts", 2023, <https://arxiv.org/abs/2307.03172>
12. Brian W. Kernighan, Rob Pike: The Practice of Programming, Addison-Wesley, 1999, <https://www.informit.com/store/practice-of-programming-9780201615869>
13. Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala, Edwin Zhang: "Why Language Models Hallucinate", 2025, <https://arxiv.org/abs/2509.04664>
14. Alan M. Turing: "Computing Machinery and Intelligence", Mind, October 1950, <https://web.mit.edu/practicum/www/turingab.htm>
15. IEEE Spectrum: "Why People Demanded Privacy to Confide in the World's First Chatbot", <https://spectrum.ieee.org/why-people-demanded-privacy-to-confide-in-the-worlds-first-chatbot>
16. Hadas Kotek, Rikker Dockum, David Q. Sun: "Gender bias and stereotypes in Large Language Models", 2023, <https://arxiv.org/abs/2308.14921>
17. Civil Resolution Tribunal of British Columbia: Moffatt v. Air Canada, 2024 BCCRT 149, 14 February 2024, <https://s3.amazonaws.com/IGG/AI+Part+1+-+Materials/Moffatt+v.+Air+Canada.pdf>
18. Mistral AI, "API pricing", <https://docs.mistral.ai/inference/pricing>
19. German Copyright Act (Urheberrechtsgesetz), section 44b, <https://dejure.org/gesetze/UrhG/44b.html>
20. Regulation (EU) 2024/1689 (AI Act), article 53, <https://artificialintelligenceact.eu/article/53/>
21. Nicholas Carlini and others: "Quantifying Memorization Across Neural Language Models", 2022, <https://arxiv.org/abs/2202.07646>
22. European Audiovisual Observatory, IRIS Merlin: "Munich Regional Court upholds GEMA's claim", on the judgment of 11 November 2025, 42 O 14139/24, <https://merlin.obs.coe.int/download/10428/pdf>; on the appeal: <https://ailawsuittracker.com/cases/gema-v-openai/>
23. United States Copyright Office: NewsNet 1060, on "Copyright and Artificial Intelligence, Part 2: Copyrightability", 29 January 2025, <https://www.copyright.gov/newsnet/2025/1060.html>
24. Alibaba Cloud, Qwen documentation, "Key Concepts", section "Tokens & Tokenization", <https://github.com/QwenLM/Qwen3/blob/main/docs/source/getting_started/concepts.md>

Lotte, her family and the notes are invented, and so is the book "The Practice of Quiet Code". The answers of the model are not.
