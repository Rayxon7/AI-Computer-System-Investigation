# Methodology

## Module A: logs

**Data.** `step1_make_logs.py` picks one of 6 causes for each of 60 incidents and writes its errors to a log. To make the task harder:

- each error has a 15% chance of not being written
- 40% of incidents may lose one whole log source
- 30% of incidents may contain one extra error, which is usually misleading

These are probabilities, so the exact counts differ. The random seed is 42, so everyone gets the same data.

**Methods.**

1. *Simple rule:* take the first error and choose the first cause that matches it.
2. *Evidence agent:* start with all causes, then keep only those that match each new error. If an error conflicts with the earlier evidence, ignore it and report the conflict. This agent follows fixed rules and is not an AI model.
3. *Improved agent:* give every cause one point for each error it matches, then choose the cause with the highest score. If the scores are equal, return all of them. This agent was added after the first results.
4. *AI model:* receives the same cause table and log as text.

The AI model was Claude (Anthropic). It was tested on incidents 1-10.

**Scoring.**

| Result | Meaning |
|---|---|
| correct | One cause named, and it is right |
| wrong | One cause named, and it is wrong |
| unsure, truth included | Several causes left, and the true one is among them |
| unsure, truth missed | No cause named, or several causes without the true one |

## Module B: binaries

**Data.** 20 small C functions, all named `target`. Each is compiled with gcc at O0 (no optimization) and O2 (optimization). `objdump` turns the result into readable instructions.

**Methods.**

1. *Simple rules:* a backward jump means a loop, a call to itself means recursion, and a `div` instruction means division.
2. *AI model:* answers the same three questions and also chooses the program's purpose from 20 names.

Claude was tested on programs 1-5 at O0. It has not been tested at O2 yet.

**Scoring.** Every answer is compared with the original C source. Remainder (`%`) counts as division.

## Fair testing

- Use a new chat for every AI prompt.
- Record the model name, version and date.
- Keep all answers, including bad ones.
- Give the AI only the prompt, never the source code or the true answers.
