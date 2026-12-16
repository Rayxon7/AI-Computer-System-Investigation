# Research proposal

## Objective

Study how well simple methods and AI models can investigate computer systems, using two kinds of evidence: log files and compiled programs.

## Research questions

1. **Module A:** How well can an agent find the root cause of a failure from logs, especially when some logs are missing?
2. **Module B:** How well can an AI model explain a compiled program, and does compiler optimization make this harder?

## Hypotheses

- **H1:** Combining all errors gives fewer wrong answers than trusting the first error.
- **H2:** Simple rules make more mistakes on optimized programs (O2) than on unoptimized ones (O0).
- **H3:** An AI model can identify a program's purpose, but is less accurate on O2 than on O0.

## Scope

- 60 artificial incidents with 6 possible causes
- 20 small C programs, each compiled in 2 ways
- No real company data and no malicious software

## Limits known from the start

Artificial data is simpler than real data, and the samples are small. The results show how the methods behave here, not how they would perform in industry.
