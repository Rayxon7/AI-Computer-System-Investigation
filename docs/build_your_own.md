# How to build your own version

Use this repository as an example. Type your own code and make your own choices, so you can explain every line in an interview.

## Change these parts

| Part | Idea |
|---|---|
| Module A causes | Choose one world you know: a school network, a game server, a hospital |
| Module A errors | Write 5-6 causes with 3-4 errors each. Let some causes share errors |
| Module A question | What happens if 2 logs are missing? What if half the incidents have misleading errors? |
| Module B programs | Write your own 10-20 small C functions |
| Module B rules | Add a rule that finds nested loops or array access |
| AI model | Compare two models, or two ways of asking the question |

## Work plan

1. **Understand.** Run `investigate.py` on 5 incidents and solve each one on paper first.
2. **Module A.** Write your own cause table, then your own version of the agent.
3. **Module B.** Write 10 C functions. Find the loop in the assembly by eye before using code.
4. **AI.** Collect at least 10 AI answers per module.
5. **Report.** Replace every number and sentence in the report with your own.

## Questions you should be able to answer

1. Why does the agent keep several suspects instead of always choosing one?
2. Why is the agent wrong on incident 9? How would you fix it?
3. Is the evidence agent an AI model? (No. It follows fixed rules.)
4. Why do the rules find only 15 of 20 division answers correctly?
5. Why does recursion disappear when `factorial` is compiled with O2?
6. Why are artificial logs easier than real logs?

## Optional: try Ghidra

[Ghidra](https://github.com/NationalSecurityAgency/ghidra) is a free tool that turns machine code back into C-like code. Compile one of your own programs, open it in Ghidra, and compare its output with your source file.
