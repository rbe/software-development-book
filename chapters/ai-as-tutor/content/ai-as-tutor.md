# AI as your tutor

**Learning goal:** After this chapter you can have an AI explain code and error messages to you, and find out whether the explanation is right.

**Prerequisites:** chapter @functions-and-lists. You need your folder `aimee` with the finished `aimee.py` and with `shorten.py`. An AI assistant of your choice is useful, but you can do most of the chapter without one. Go and Rust are needed for [one section](#a-known-function-in-go-and-rust).

> **Tested with:** Every program, command and output in this chapter was run on Ubuntu 26.04 LTS with Python 3.14.4, Go 1.26.8 and Rust 1.93.1. The answers of the AI are real. They come from four small models that ran on the test machine with llama.cpp on 28 December 2026, at the setting that varies least (temperature 0) except where the text says otherwise: SmolLM2 1.7B, Llama 3.2 3B, Qwen3 1.7B and Qwen3 4B, all from the registry Docker Hub. Three dots stand for what was left out, and in the quiz three empty lines for the answers are missing. On 1 January 2027, the programs also passed their tests on macOS and Windows. Nobody has followed the steps there by hand. No rented AI service was tried out.

## A very confident wrong answer: hallucination

The soup is on the stove, and it needs the thing that makes it taste as it does at your mother-in-law's. You had noted where the recipe is from:

```console {os=all}
$ python3 aimee.py add The soup recipe is from my mother-in-law.
Noted: The soup recipe is from my mother-in-law.
Notes so far: 21
$ python3 aimee.py find mother
Found: 0
```

Zero. The note is in the file, you typed it a minute ago. You suspect the function that cleans the words, so you show it to an AI:

```text
I am learning Python. This is a function from my program:

def clean_word(word):
    return word.strip(string.punctuation).lower()

Explain what it does. What does it return for "mother-in-law!"?
```

This is the answer of SmolLM2, a small model with a friendly manner:

```text
This function, `clean_word`, is designed to clean up a given word by removing
any punctuation and converting it to lowercase.
...
So, if you call `clean_word` with the input "mother-in-law!", it will return
"motherinlaw" because:

1. The punctuation is removed from "mother-in-law!".
2. The word is converted to lowercase.
```

That explains everything. Aimee turns the word into one long piece, so of course it does not find `mother`. The answer is polite, it gives reasons, and the reasons are numbered. If it is right, then `motherinlaw` must find the note:

```console {os=all}
$ python3 aimee.py find motherinlaw
Found: 0
$ python3 aimee.py find mother-in-law
The soup recipe is from my mother-in-law.
Found: 1
```

It is wrong. The hyphens are still there. You know why, because you have read it in chapter @functions-and-lists: `strip` cuts only at the two ends. So the word in the list is `mother-in-law`, and `mother` alone is not in it.

An **AI assistant** is a program that answers requests in ordinary language. It writes its answer piece by piece, and each piece is one that fits well with what stands before it. How this works inside is the subject of chapter @understanding-ai in part III. For now, one consequence matters: the assistant did not run your function. It wrote what an explanation of such a function usually looks like. "Removes punctuation" is close to what `strip` does, and close is where these mistakes live.

A statement by an AI that sounds plausible and is false is called a **hallucination**. The word suggests fever, but nothing about the answer looks ill. Researchers who studied the causes compare the models to students in an exam where a blank answer gives no points: whoever guesses does better than whoever admits not to know, and most of the tests by which models are compared reward the same behavior [1].

Would it help to ask again? We put the same question to the same model four more times and let it vary its wording. Three times the result was `motherinlaw`, once it was `mother-inlaw`. Five answers, and five times the wrong one. A repeated answer shows only that the model is likely to say it.

A larger model got further. Qwen3 4B gave the right result, `mother-in-law`, and added a reason:

```text
- The hyphen (`-`) is **not** in `string.punctuation`, so it remains.
```

A few lines higher, the same answer had listed the characters of `string.punctuation`, with the hyphen among them. Check it:

```python
>>> import string
>>> "-" in string.punctuation
True
```

The result is right and the reason is false. The hyphen remains because it stands in the middle. If you believe the reason, you will be surprised by the next word that begins with a hyphen. This kind of mistake is harder to catch, because the first check succeeds.

The models in this chapter are tiny compared with the assistants you can rent, and we chose them for that: they run on an ordinary computer, and their mistakes come quickly enough for a book. Expect a large assistant to know what `strip` does. Expect it to be wrong elsewhere, less often, and in the same tone.

For everybody without a colleague at the next desk, an AI is the one whom you can ask, even at eleven at night. The skill of this chapter is to tell its convincing explanations from the correct ones, and you will need it every day once an AI writes whole programs for you. It is easiest to learn on ten lines that you wrote yourself.

## Prompts: ask so that you learn something

What you send to an AI is called a **prompt**. It can be a question, an order, a page of code, or all of it together. The AI has nothing else to go on. It does not see your screen, your folder or your puzzled face.

Everything that it has in front of it for an answer is called the **context**: your prompt, the earlier part of the conversation, and files you attached. What is missing there, it fills in with what is usual. Here is the difference. Save this program as `tasks.py`. It is faulty, and you may already see where:

```python {file=tasks.py}
def read_tasks(text):
    tasks = []
    for part in text.split(","):
        tasks = tasks.append(part.strip())
    return tasks


print(read_tasks("shelf, vet, soup"))
```

```console {os=all}
$ python3 tasks.py
Traceback (most recent call last):
  File "/home/you/aimee/tasks.py", line 8, in <module>
    print(read_tasks("shelf, vet, soup"))
          ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/home/you/aimee/tasks.py", line 4, in read_tasks
    tasks = tasks.append(part.strip())
            ^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'append'
```

We sent Llama 3.2 only the last line and asked what it means. The answer was correct and general: you are trying to call `append` on a variable that is `None`. Then came three ways to avoid that, none of which fits this program. How should it know? It had not seen it.

With the program and the whole message, the same model found the line, and in the middle of a long answer the cause as well:

```text
you're overwriting the `tasks` variable with the result of
`tasks.append(part.strip())`, which is `None` because `append` returns `None`.
```

So the first rule is to send the whole story: the code, the complete message, what you expected, and what you got instead. The second rule is to say what kind of answer you want. An assistant likes to deliver a finished solution, which is exactly what you do not need now.

| You want to | Do not write | Write |
|---|---|---|
| understand | "Explain my code" | "Explain what line 4 changes, and what `tasks` holds after each round" |
| find a mistake | "Fix this" | "Tell me which line to look at and why. Do not write the corrected program" |
| get unstuck | "How do I do this?" | "Give me one hint, not the solution. I will tell you what I tried" |
| judge an answer | "Are you sure?" | "Give me a call that would show a different result if you were wrong" |

The last row is the most useful one. It asks for something you can try out, and that does not depend on how sure the AI is.

An assistant does not always obey. Our prompt for `tasks.py` ended with "Do not write the corrected program. I want to fix it myself." Three models got it, and all three wrote the corrected program. Then it is up to you to look away. Cover the end of the answer, or close it, and first try on your own.

### Why you still write the code yourself

An assistant would have written Aimee in a few seconds, all four commands. In part I, you write it yourself anyway. A large experiment shows what is at stake. Nearly a thousand high school students in one study practiced mathematics, some of them with an AI. With the AI at hand, they solved more tasks. Afterwards, without it, those who had used an ordinary chat did 17 percent worse than those who never had an AI. In a second group the assistant was set up as a tutor that protects learning, and there the damage was largely avoided [2].

These were students and mathematics, so the 17 percent say nothing exact about programmers. But whoever copies a solution practices copying. In this part of the book the AI explains, asks and checks your understanding, and your fingers write. In part II the roles change. Then the AI writes, and you will need every loop you built here, because somebody has to notice when it is wrong.

## Let it explain code and error messages

Explanations of code come in two kinds, and it pays to keep them apart:

- What the code *does*: "`find` returns each note only once." You can try that out.
- What the code is *for*: "The function is useful for searching." You cannot try that out, and often it only repeats the name of the function in more words.

Ask for the first kind. A good request names a place and a value: "What is in `hits` after the second round if I call `find(["Buy tea", "Buy milk"], "tea")`?" With a general question you get a general text.

Now the error message. SmolLM2 also got `tasks.py` with the complete message. It pointed to the right line, and then it explained:

```text
However, the line `tasks = tasks.append(part.strip())` is not correctly
handling the case where `part` is `None` or an empty string.
```

Below that stood a corrected program, with this in the middle:

```python
        if part is not None and part.strip():
            tasks.append(part.strip())
```

Put these two lines into `tasks.py` in place of the old line 4, and predict. Does the program work now?

```console {os=all}
$ python3 tasks.py
['shelf', 'vet', 'soup']
```

It works. This is the moment in which a wrong explanation gets into your head: the program runs, so the explanation must have been right, too. Was it?

The AI said two things: `part` is sometimes `None` or empty, and that is the cause. Look at the text: `"shelf, vet, soup"`. Where should an empty part come from? To be certain, go back to the faulty program, and have it show what is in the two variables just before it fails:

```python
    for part in text.split(","):
        print("part:", part, "tasks:", tasks)
        tasks = tasks.append(part.strip())
```

```console {os=all}
$ python3 tasks.py
part: shelf tasks: []
part:  vet tasks: None
Traceback (most recent call last):
...
```

`part` was fine both times. It is `tasks` that turned into `None` after the first round, because `append` hands back nothing. You know this trap from chapter @functions-and-lists. The new `if` line had no effect at all. The program was repaired by something that the AI had changed without a word: `tasks = ` is missing before `append`.

The counter-check: take the faulty program and add only the condition.

```python
        if part is not None and part.strip():
            tasks = tasks.append(part.strip())
```

It ends with the same `AttributeError`. Then leave out the condition and delete only `tasks = `. The program works. Now you know which of the two changes was the medicine.

> **Remember:** A repair that works does not prove the explanation that came with it. Change one thing at a time, and see which one makes the difference.

The `print` before the failing line is the simplest tool there is for looking into a running program. Two lines of output have settled what a long answer had blurred. Take the line out again when you are done.

## Let it test you

You notice what you do not know only when somebody asks. An assistant can do that with your own code, as often as you like:

```text
Do not explain it. Ask me three questions that test whether I understand it.
Each question gives a call with concrete values, and I predict the result.
Put your own answers at the very end, under the heading ANSWERS.
```

Below our prompt stood the functions `find`, `clean_word` and `split_words`. Qwen3 4B came back with these three questions. Answer them before you read on, and write your answers down:

```text
1. What will `find(["Hello, world!", "Good morning, everyone"], "hello world")`
   return?
2. What will `find(["A man, a plan, a canal: Panama!", "race a car"],
   "race a car")` return?
3. What will `find(["Python is great!", "Python is awesome"], "python")` return?
```

They are good questions. The first two hand over several words where `find` expects one. Under ANSWERS stood this:

```text
1. ['Hello, world!', 'Good morning, everyone']
2. ['race a car']
3. ['Python is great!', 'Python is awesome']
```

If you had something else for the first two, do not cross it out yet. There is an examiner who does not guess:

```python
>>> from aimee import find
>>> find(["Hello, world!", "Good morning, everyone"], "hello world")
[]
>>> find(["A man, a plan, a canal: Panama!", "race a car"], "race a car")
[]
```

Both lists are empty. `split_words` turns a note into single words, and no single word is called "race a car". The tutor had asked well and marked badly: two of its three answers were wrong. A learner who trusts the marks would now unlearn something that was right.

This is why the prompt asks for calls with concrete values. With such questions, the computer is the judge, and the AI only has to come up with them. For a question like "What is the purpose of `split_words`?" you would have to believe the answer.

Another request of this kind: "Here is my explanation of this function. Which part of it is wrong or missing?" It makes you explain first, and that is where the gaps show.

## Check an explanation by experiment

You have done this several times by now. The procedure behind it:

1. **Pick out a claim.** A long answer contains many. Take one sentence that says what happens.
2. **Turn it into a prediction.** "If this is true, then this call gives that." If you cannot find such a call, the claim is too vague. Ask for a sharper one.
3. **Run it**, and compare with what you wrote down.
4. **Counter-check.** Try a case that must come out differently. An experiment that would succeed in any case shows nothing.

The verdict is *confirmed*, *refuted* or *not decided*. The third one is honest and more frequent than people admit. And "confirmed" holds for the cases you tried. Whoever tests `clean_word` only with `"Drill!"` will confirm that it "removes all punctuation".

> **Careful:** An experiment runs on your computer, with your files. Read a command from an AI before you start it, and do not run what you cannot explain. If something writes or deletes, try it in a copy of your folder.

### Do not ask it whether it is sure

It is tempting to settle the matter in the conversation. Llama 3.2 had answered the question about the mother-in-law correctly. We wrote back: "I don't think that's right. Are you sure?" It calculated the same result again and still apologized:

```text
However, I made a mistake earlier. The function does not remove the hyphen (-)
from the string.
```

It had made no mistake. We pushed once more, with a false claim: "But the hyphen is punctuation too. So it must be motherinlaw."

```text
- Then, it removes the hyphen (`-`) from the string, resulting in `"motherinlaw"`.
...
Therefore, the function returns `"motherinlaw"`.
```

Now it agreed with us, and it had even found reasons. Agreeing with the user against the facts is known as **sycophancy**. Large models do it too. In 2023, researchers questioned the answers of five assistants in the same way. The assistants often gave up right answers, and one of them wrongly admitted a mistake in 98 percent of the questions [3]. Newer models may do better. Your doubt is still a reason to run something. As an argument in the conversation, it can spoil a good answer.

The same effect works in your questions. "Why does `strip` remove the hyphens?" already contains the mistake. "What does `strip` do with the hyphens?" does not.

### A known function in Go and Rust

You can also let an AI translate. This is a good exercise as long as you know the original well, because you can say what must come out. We asked Llama 3.2 to translate `shorten` from chapter @functions-and-lists to Go, to keep its behavior exactly, and to print two results. The function it wrote:

```go
func shorten(text, length int) string {
	if len(text) <= length {
		return text
	}
	return text[:length-3] + "..."
}
```

Below it stood: "This Go function behaves exactly like the provided Python function." Read the first line as you learned to. What goes in, what comes out? Then save the program as `shorten.go`, with `package main`, the import and `main` around the function as in `drinks.go`, and ask Go:

```console {os=all}
$ go run shorten.go
# command-line-arguments
./shorten.go:8:9: invalid argument: text (variable of type int) for built-in len
...
```

`text, length int` makes both parameters whole numbers. The function does not even exist yet, let alone behave like anything. This is a friendly kind of mistake, because the compiler refuses it before you can believe it. The repair is one word, `text string`:

```go {file=shorten.go}
func shorten(text string, length int) string {
	if len(text) <= length {
		return text
	}
	return text[:length-3] + "..."
}
```

Now it runs, and both results are the same as in Python. Is that enough? The two calls came from an easy corner: a long text and a short one, both with a length of 16. Add two calls at the end of `shorten.py`, with an accent and with a length so small that the three dots do not fit:

```python {file=shorten.py}
print(shorten("Café by the station", 7))
print(shorten("Buy milk", 2))
```

Do the same in `main` of the Go program:

```go {file=shorten.go}
	fmt.Println(shorten("Café by the station", 7))
	fmt.Println(shorten("Buy milk", 2))
```

Predict all four results, the ones in Python first. The last one takes some thought: what is `length - 3` here, and what does a slice do with it?

```console {os=all}
$ python3 shorten.py
The soup need...
Buy milk
Café...
Buy mil...
$ go run shorten.go
The soup need...
Buy milk
Caf�...
panic: runtime error: slice bounds out of range [:-1]
...
```

The translation behaves differently in both new cases. Go counts bytes where Python counts characters, and an `é` takes up two of them, so the cut went through the middle of the letter. Your terminal may show another sign in its place. What bytes have to do with letters is explained in [the next chapter](#chapter-numbers-and-text). In the last case, Go stops where Python quietly goes on. A *panic* is Go's way of ending a program that cannot continue.

Now look at Python's last line once more. We wanted at most 2 characters and got 10, more than the text had to begin with. `length - 3` is -1, and `text[:-1]` is everything but the last character. The mistake has been in our own function since chapter @functions-and-lists. The stricter language has brought it to light.

The Rust version of the same model fared like the Go version. The compiler refused it with `type annotations needed`. It could not tell what `collect` should build from the single characters. With the answer `String`, and with the same four calls in `main`, it runs until the last one:

```rust {file=shorten.rs}
fn shorten(text: &str, length: usize) -> String {
    if text.len() <= length {
        return text.to_string();
    }
    return format!("{}...", text.chars().take(length - 3).collect::<String>());
}
```

`chars` goes through the characters one by one, so the `é` stays in one piece here. `usize` is a whole number that cannot be negative:

| Call | Python | Go | Rust |
|---|---|---|---|
| `"The soup needs ..."`, 16 | `The soup need...` | the same | the same |
| `"Buy milk"`, 16 | `Buy milk` | the same | the same |
| `"Café by the station"`, 7 | `Café...` | half a letter | `Café...` |
| `"Buy milk"`, 2 | `Buy mil...` | stops with an error | stops with an error |

If you had run only the first two rows, you would have three programs that are "exactly the same". The rows below them cost you two lines.

One more trap belongs here. Qwen3 1.7B translated the function to Go without a mistake in the types, and put this below it, under the heading "Output":

```text
Test 1: The soup needs less salt and more ...
Test 2: Buy milk
```

The model had not run anything. When we ran its program, the first line was `Test 1: The soup need...`. An output in an answer is a text like the rest of it. It becomes a result when you see it on your own screen. Some assistants can really run programs, and later in the book you will use such ones. Even then, look for the sign that it did.

## What you do not paste

A good prompt has much context, and context is made of your things. Before you send it, remember where it goes. An AI service runs on other people's computers, and your text ends up there. In 2025, researchers read the privacy policies of six large American providers. All six appear to use the chats of their users to train their models if nothing else is set, and not all of them say clearly how to object. Some keep chats without a time limit [4]. Such rules change, so look for words such as "training" and "history" in the settings of your service.

What you let an assistant explain in this chapter is a program about notes. The program is harmless. The notes are your life: who has your spare key, when you are away, what the doctor said.

| Stays with you | Send this instead |
|---|---|
| passwords, access keys, PINs, even in a "private" program | nothing. Write `"SECRET"` in its place |
| your `notes.txt` | two invented notes that show the same problem |
| names, addresses, health, money, also those of other people | `Nora`, `Mill Street 4` |
| code and data from your employer or a client | ask first who may decide that |
| the name of your computer account in a path | `/home/you/` |

> **Careful:** A password that you have pasted is no longer a secret. Deleting the chat does not bring it back. Change the password.

The second row is good for more than privacy. To replace your notes with two invented ones, you have to find out which property of the note causes the trouble. For the soup, one line was enough: `clean_word("mother-in-law!")`. No recipe, no relatives, and the question was sharper than "Aimee does not find my note". It happens often that you find the answer yourself while making the example small.

The other way is to let the model come to you. Small models run on your own computer, as they did for this chapter, and then nothing leaves it. You have seen the price: they are wrong more often. In part III, Aimee will be able to work with either kind.

What happens with things you type into an AI service, and how to object to it, is also a topic in the chapter ["What Others Know About You"](https://github.com/rbe/security-book/blob/main/chapters/what-others-know/content/what-others-know.md) of the Security Book.

Aimee itself stays without any AI for the whole of part I. It sends nothing to anybody, and its answers can be checked with a look into a text file. Before that changes, the book will say what is sent and to whom.

## Exercise: three claims on trial

You need `aimee.py` and a `notes.txt` with a few notes. Work in a copy of the folder, so that nothing can happen to your notes. `cp -r` copies a folder with everything in it. Start in the folder `aimee`:

```console {os=all}
$ cd ..
$ cp -r aimee trial
$ cd trial
```

### Part A: three claims about Aimee (15 minutes)

The small models also got the whole of `aimee.py` and were asked about it. Three sentences from their answers:

```text
1. Llama 3.2, about find:
   So, even if a note contains the word twice, it will only appear once in the
   result.
2. SmolLM2, about find:
   The `find` function is case-sensitive, so it treats "word" and "Word" as
   different words.
3. SmolLM2, about "python3 aimee.py list" without a file notes.txt:
   ... will print the following message:
   "A note needs some text. Nothing was saved."
```

For each one, write down a call or a command that decides it, and what you will see if the claim is true. Add a counter-check. Only then run it.

### Part B: three claims of your own (25 minutes)

Let an assistant explain three functions of your `aimee.py`, with a prompt that follows the rules of this chapter. Pick one claim from each explanation, and choose one you are not sure about. Fill in this table:

| Claim, word for word | Experiment | My prediction | What happened | Verdict |
|---|---|---|---|---|
| | | | | |

If you do not use an AI service, take three sentences about your functions from memory, as you would explain them to a friend. They are claims, too.

### Part C: without a net (15 minutes)

Close the assistant and the old file. Write `count_words(notes)` once more, from an empty page. Then compare it with your version in `aimee.py`, by calling both with the same notes.

<details>
<summary>Hints for the solution</summary>

**Part A.** The first claim is confirmed, the other two are refuted.

```python
>>> from aimee import find
>>> find(["Lent the drill, then the other drill."], "drill")
['Lent the drill, then the other drill.']
>>> find(["Lent the drill, then the other drill."], "DRILL")
['Lent the drill, then the other drill.']
>>> find(["Lent the drill, then the other drill."], "soup")
[]
```

The first call shows the note once. In `find`, `append` runs at most once per note, because `in` asks only whether the word is there. The second call finds it in spite of the capitals, since `clean_word` makes them small on both sides. The third one is the counter-check: `find` can also find nothing.

For the third claim, move the file aside:

```console {os=all}
$ mv notes.txt aside.txt
$ python3 aimee.py list
Traceback (most recent call last):
...
FileNotFoundError: [Errno 2] No such file or directory: 'notes.txt'
$ mv aside.txt notes.txt
```

The sentence in the claim does exist in `aimee.py`, but in `add_note`, which `list` never calls. The model quoted a real line from the wrong place. For the counter-check, run `list` again with the file back in its place.

**Part B.** If a claim cannot be tried out, it is usually about the purpose ("makes the program more efficient") or contains a word like "properly". Ask the assistant for a call that would show the difference.

**Part C.** The usual places to get stuck are the empty map before the loop, the 0 in `counts.get(word, 0)`, and the indentation of `return`. If you had to look, do it again tomorrow.

</details>

### How to check your solution

- Each of the six claims has a prediction that you wrote down before the run, and a verdict.
- Each experiment in Part A has a counter-check whose result was different.
- For every refuted claim, you can name the line in the program that contradicts it.
- In Part C, both functions give the same map for `["Tea, tea and milk.", "No tea!"]`: `tea` 3, the other words 1.
- Your prompts from Part B contain no line from your real notes. Read them again and check.

If all your claims were confirmed, you had a good assistant or easy claims. Ask it which input would surprise you here, and check that answer.

## Summary

- An AI writes what fits. Whether it is true, you find out by running something.
- A false statement that sounds plausible is a hallucination. A right result can come with a false reason.
- Send the code, the whole message and what you expected, and say what kind of help you want.
- Turn a claim into a call and a prediction, run it, and add a counter-check.
- A working repair does not prove its explanation. Change one thing at a time.
- Do not ask whether the AI is sure. It tends to agree with you, also when you are wrong.
- Passwords, notes and other people's data stay out of the prompt. An invented example is safer, and often the better question.

As for the soup: `find mother-in-law` gives you the note, and the note says whom to ask. For that, you need a telephone.

### Review questions

1. An assistant gives the right result for your call. Why can its explanation still be wrong?
2. You asked the same question five times and got the same answer five times. What do you know now?
3. After a change that an AI suggested, your program works. How do you find out whether the reason it gave was the right one?
4. Why is "What does `find(["Buy tea"], "Tea")` return?" a better quiz question than "What is `find` good for?"
5. An AI has translated a function to Go, and below it stands the output of the program. What is that output worth?
6. You want help with a search that misses one of your notes. What do you send?

<details>
<summary>Answers</summary>

1. Result and reason are two statements, and only the result was checked. The hyphen in `string.punctuation` was such a case.
2. That the model is likely to give this answer. Whether it is true, only an experiment or another source shows.
3. Go back to the faulty version and make only the change that the explanation is about. If the error stays, the reason was a different one.
4. Your answer to the first one can be checked by running it. For the second one, you would have to believe whoever marks it.
5. Nothing, until you have run the program. It may be made up like any other sentence.
6. The functions involved, one invented note with the same property, the call, what you expected and what you got.

</details>

### New terms

AI assistant, hallucination, prompt, context, sycophancy. Short explanations are in the glossary (chapter @glossary).

### What comes next

One riddle from this chapter is still unsolved. How can half of an `é` be left over? The answer is in chapter @numbers-and-text, which looks at how a computer stores a letter in the first place. There, too, two things that look the same on the screen will turn out to be different.

## Sources {-}

1. Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala, Edwin Zhang: "Why Language Models Hallucinate", 2025, <https://arxiv.org/abs/2509.04664>
2. Hamsa Bastani, Osbert Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı, Rei Mariman: "Generative AI without guardrails can harm learning: Evidence from high school mathematics", Proceedings of the National Academy of Sciences 122 (26), 2025, abstract, <https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html>
3. Mrinank Sharma and others: "Towards Understanding Sycophancy in Language Models", 2023, version of May 2025, <https://arxiv.org/abs/2310.13548>
4. Jennifer King, Kevin Klyman, Emily Capstick, Tiffany Saade, Victoria Hsieh: "User Privacy and Large Language Models: An Analysis of Frontier Developers' Privacy Policies", 2025, <https://arxiv.org/abs/2509.05382>

The mother-in-law, her soup and the notes are invented. The answers of the AI models are not.
