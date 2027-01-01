# How a language model works

Read Part A and step 3 of `../book.md` first.

- **Learning goal:** After this chapter you can explain how a language model produces text, and predict where it goes wrong.
- **Prerequisites:** chapter @algorithms and chapter @networking. You need your folder `aimee` with `notes.py`, `model.py`, `text.py` and the folder `collection`. For the parts with a real model, you need about 7 GB of free memory and 2.5 GB of space on the disk. Without them, you can read the outputs here and do the exercise with any assistant.
- **Why it matters:** Alone: you can judge without outside advice what a model will do for you. With AI: if you know how mistakes arise, you look for them in the right place.
- **Languages:** Python leads. Go and Rust have no part here, because the idea lies in the counting and not in the language.
- **Aimee:** its own code stays the same. A side experiment beside it: `wordmodel.py` learns from the collection or from the reader's notes and invents new ones. `next_token.py` and `ask.py` look into a local model.
- **People:** Marvin Minsky and Seymour Papert, Yann LeCun and Yoshua Bengio, Fei-Fei Li, Alan Turing, Joseph Weizenbaum.
- **Security Book:** `what-others-know`: what happens with text that goes to an AI service; `data-protection`: AI services at work. Both in the section on cloud or desk.
- **Box "Tested with":** Ubuntu 26.04 LTS, Python 3.14.4, llama.cpp 8681, Qwen3 4B Instruct 2507. Not run: the download with `-dr`, a rented service. On 1 January 2027, the tests also passed on macOS and Windows, with a small program in place of the model.

## Opening scene
A game in a traffic jam: say the next word. Grandma does the work of a language model. The summary returns to it.

## Outline and content
- The next word: what a model predicts
  A probability for each next piece, then the circle. The true word is in place 41.
- Machine learning in brief
  Rules by hand or numbers set by examples. No mathematics.
- Build a tiny language model
  Claude Shannon by hand, then `learn`, `choose`, `write`. One word before gives nonsense, two give a false sentence that sounds true, three recite.
  - Why not simply look back further?
- Tokens, probability and temperature
  A local model with llama.cpp. Tokens and what they explain. The same knob for temperature in both models.
  - Set up a model of your own
  - Tokens
  - Probability
  - Temperature
- Training and fine-tuning
  Weights, training in four steps, backpropagation (Hinton and others, who did not invent it), attention in words, inference. From continuing to answering. When fine-tuning pays.
  - From continuing to answering
- The context window
  The note in the context changes 0.4 to 91.5 percent. The limit, and no learning from a conversation.
- Why models make things up
  Real wrong answers, and a table from which the reader can predict them.
  - It sounds as if somebody were there
    Turing's game, and Weizenbaum's experience with ELIZA.
- Bias, and who is responsible
  Nurse and mechanic. Moffatt v. Air Canada.
- In the cloud or on your desk
  A table, the need for memory, open weights and licenses, what is sent to whom.
- Cost, data and copyright
  A calculation with a dated price. Three questions about copyright, no legal advice.
  - What an answer costs
  - Whose text is it?
- Exercise: ten questions, and you bet first
  See below.

## Figures
- `next-token.svg`: one round of the circle: text, model, probabilities, lot, longer text. Caption: "One round for one piece of text. Many oddities of AI answers follow from this circle."

## Exercise
- Part A: bet on ten questions, with a reason (10 minutes)
- Part B: ask, and check every answer without an AI (20 minutes)
- Part C: repair two answers through the context or a program (15 minutes)
- Part D: the word model with the reader's own notes (15 minutes)
- Last line of the exercise: a note about what surprised the reader, into their own folder of notes. @one-weekend searches them.

## Take care
- The probability of a token is no measure of truth.
- The digits of the probabilities vary a little from run to run ("kitchen" 9.3 or 10.4 percent).
- With `random.seed(1)`, the invented notes are the same each time. A change of the collection or of the order of the draws changes them.
- Canberra appears first where the model knows it, in the section on why models make things up.
- "token" is explained in chapter @query-language. Here the new term is the tokenizer.
- The model gets 3 letters in "strawberry" wrong with 4, and the weekday of 14 May 2026 wrong with Wednesday.
- Look up prices and the state of the appeal in GEMA against OpenAI again before every release.

## New terms
machine learning (Maschinelles Lernen), language model (Sprachmodell), tokenizer (Tokenizer), weight (Gewicht), training (Training), backpropagation (Fehlerrückführung), attention (Attention), inference (Inferenz), temperature (Temperatur), fine-tuning (Nachtrainieren), context window (Kontextfenster), bias (Verzerrung)

## Sources
- Claude E. Shannon: "A Mathematical Theory of Communication", Bell System Technical Journal 27, 1948, section 3, reprint, <https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf>
- llama.cpp, "Quick start", <https://github.com/ggml-org/llama.cpp>
- David E. Rumelhart, Geoffrey E. Hinton, Ronald J. Williams: "Learning representations by back-propagating errors", Nature 323, 1986, <https://www.doi.org/10.1038/323533A0>
- Jürgen Schmidhuber: "Deep Learning in Neural Networks: An Overview", 2014, section 5.5, <https://arxiv.org/pdf/1404.7828>
- Mikel Olazaran: "A Sociological History of the Neural Network Controversy", Advances in Computers 37, 1993, <https://gwern.net/doc/ai/nn/1993-olazaran.pdf>
- University of Toronto: "A.M. Turing Award, the 'Nobel Prize of computing,' given to Hinton and two other AI pioneers", 2019, <https://www.utoronto.ca/news/am-turing-award-nobel-prize-computing-given-hinton-and-two-other-ai-pioneers>
- Olga Russakovsky and others: "ImageNet Large Scale Visual Recognition Challenge", 2014, <https://arxiv.org/abs/1409.0575>
- Ashish Vaswani and others: "Attention Is All You Need", 2017, <https://arxiv.org/abs/1706.03762>
- Long Ouyang and others: "Training language models to follow instructions with human feedback", 2022, <https://arxiv.org/abs/2203.02155>
- Edward J. Hu and others: "LoRA: Low-Rank Adaptation of Large Language Models", 2021, <https://arxiv.org/abs/2106.09685>
- Nelson F. Liu and others: "Lost in the Middle: How Language Models Use Long Contexts", 2023, <https://arxiv.org/abs/2307.03172>
- Brian W. Kernighan, Rob Pike: The Practice of Programming, Addison-Wesley, 1999, <https://www.informit.com/store/practice-of-programming-9780201615869>
- Adam Tauman Kalai, Ofir Nachum, Santosh S. Vempala, Edwin Zhang: "Why Language Models Hallucinate", 2025, <https://arxiv.org/abs/2509.04664>
- Alan M. Turing: "Computing Machinery and Intelligence", Mind, October 1950, <https://web.mit.edu/practicum/www/turingab.htm>
- IEEE Spectrum: "Why People Demanded Privacy to Confide in the World's First Chatbot", <https://spectrum.ieee.org/why-people-demanded-privacy-to-confide-in-the-worlds-first-chatbot>
- Hadas Kotek, Rikker Dockum, David Q. Sun: "Gender bias and stereotypes in Large Language Models", 2023, <https://arxiv.org/abs/2308.14921>
- Civil Resolution Tribunal of British Columbia: Moffatt v. Air Canada, 2024 BCCRT 149, 14 February 2024, <https://s3.amazonaws.com/IGG/AI+Part+1+-+Materials/Moffatt+v.+Air+Canada.pdf>
- Mistral AI, "API pricing", <https://docs.mistral.ai/inference/pricing>
- German Copyright Act (Urheberrechtsgesetz), section 44b, <https://dejure.org/gesetze/UrhG/44b.html>
- Regulation (EU) 2024/1689 (AI Act), article 53, <https://artificialintelligenceact.eu/article/53/>
- Nicholas Carlini and others: "Quantifying Memorization Across Neural Language Models", 2022, <https://arxiv.org/abs/2202.07646>
- European Audiovisual Observatory, IRIS Merlin: "Munich Regional Court upholds GEMA's claim", on the judgment of 11 November 2025, 42 O 14139/24, <https://merlin.obs.coe.int/download/10428/pdf>; on the appeal: <https://ailawsuittracker.com/cases/gema-v-openai/>
- United States Copyright Office: NewsNet 1060, on "Copyright and Artificial Intelligence, Part 2: Copyrightability", 29 January 2025, <https://www.copyright.gov/newsnet/2025/1060.html>
- Alibaba Cloud, Qwen documentation, "Key Concepts", section "Tokens & Tokenization", <https://github.com/QwenLM/Qwen3/blob/main/docs/source/getting_started/concepts.md>
