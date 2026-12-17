# AI Computer System Investigation

A small research project with two questions:

- **Module A:** Can we find the root cause of a system failure from its logs?
- **Module B:** Can we understand a compiled program without its source code?

Each module compares simple, non-AI methods with an AI language model. Everything is written in beginner-level Python and uses only Python's built-in libraries.

**Status:** the experiments are finished.

## Results

**Module A: finding the root cause**

| Method | Incidents | Correct | Wrong | Not sure |
|---|---|---|---|---|
| Simple rule | 60 | 46 | 13 | 1 |
| Evidence agent | 60 | 54 | 1 | 5 |
| Improved agent | 60 | 53 | 0 | 7 |
| Claude | 10 | 10 | 0 | 0 |

The improved agent never named a wrong cause, but it was unsure more often.

**Module B: understanding compiled programs (correct answers)**

| Method | Optimization | Programs | Purpose | Loop | Recursion | Division |
|---|---|---|---|---|---|---|
| Simple rules | O0 | 20 | not attempted | 20 | 20 | 15 |
| Simple rules | O2 | 20 | not attempted | 16 | 18 | 15 |
| Claude | O0 | 5 | 5 | 5 | 5 | 5 |
| Claude | O2 | 5 | 5 | 4 | 4 | 5 |

O0 means no compiler optimization. O2 means the compiler rewrote the code to make it faster.

In two of the five O2 programs, the compiler had turned recursion into a loop. Claude recognized the original recursion in one of them (factorial). In the other (greatest common divisor) it answered "loop", but its explanation said that recursion could not be ruled out.

Claude was tested on fewer cases, so its results cannot be compared directly with the other methods. The logs are artificial and the programs are small, so these results do not show how the methods would perform on real systems.

AI model: Claude (Anthropic), tested December 15-17, 2026.

## Run it

You need Python 3.8 or newer. If `python` does not work, type `python3`.

```
python run_all.py        # run every experiment
python investigate.py    # investigate one log or one program
python module_A_root_cause/my_agent.py    # test the improved agent
```

Good examples in `investigate.py`: incident 9 (the agent is wrong), incident 38 (the agent is unsure) and program 5 (the compiler removes recursion).

## Read the code in this order

| Module A: logs | What it does |
|---|---|
| `knowledge.py` | Table of causes and the errors they create |
| `step1_make_logs.py` | Creates 60 practice logs with a known cause |
| `step2_simple_rule.py` | Method 1: trust the first error |
| `step3_agent.py` | Method 2: remove suspects step by step |
| `my_agent.py` | Method 3: gives every cause points, so one misleading error cannot remove the true cause |
| `step4_experiment.py` | Compares methods 1 and 2 |
| `step5_make_ai_prompts.py` | Writes questions for an AI model |
| `step6_score_ai.py` | Scores the AI answers |

| Module B: binaries | What it does |
|---|---|
| `programs/` | 20 small C programs |
| `step1_compile.py` | Compiles them and saves the machine instructions (needs Linux, gcc, objdump) |
| `step2_analyze.py` | Finds loops, recursion and division with three rules |
| `step3_experiment.py` | Compares the rules with the source code |
| `step4_make_ai_prompts.py` | Writes questions for an AI model |
| `step5_score_ai.py` | Scores the AI answers |

Module B works on any computer because the compiled output is already saved in `assembly/`.

## Repeat the AI experiment

**Option 1: any chatbot, no installation**

1. Open a file in `ai_prompts/`, for example `module_A_root_cause/ai_prompts/incident_01.txt`.
2. Paste it into a **new** chat.
3. Save the whole reply under the same file name in `ai_answers/`.
4. Repeat for at least 10 files per module, then run `python run_all.py`.

**Option 2: a free model on your computer**

1. Install [Ollama](https://ollama.com) and run `ollama pull llama3.2`.
2. Run `python common/ask_ollama.py A`, then `python common/ask_ollama.py B`.
3. Run `python run_all.py`.

Always write down the model name and the date. If you change the logs, delete the old files in `ai_answers/` first.

## How the parts connect

```mermaid
flowchart LR
    M[investigate.py] --> A[Module A: logs]
    M --> B[Module B: binaries]
    A --> A1[Simple rule]
    A --> A2[Evidence agent]
    A --> A3[AI model]
    P[my_agent.py] --> A4[Improved agent]
    B --> B1[Simple rules]
    B --> B3[AI model]
    A1 & A2 & A3 & B1 & B3 --> R[research/results.md]
```

## Documents

- [Proposal](research/proposal.md)
- [Literature review](research/literature_review.md)
- [Methodology](research/methodology.md)
- [Results](research/results.md)
- [Research report (PDF)](https://drive.google.com/file/d/1g1SlsoffaPKjSXtSvL-DiFEGvL-4owc4/view?usp=sharing)

## Safety

The logs are artificial. The C programs are small, harmless and written for this project. Only analyze programs you wrote or have permission to study.

## Acknowledgement

The starter code and practice data were created with the help of Claude (Anthropic). I ran the experiments, collected the AI answers and added the improved agent.
