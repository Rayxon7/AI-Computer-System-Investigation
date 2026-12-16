# Literature review

These are short notes, based mainly on abstracts and summaries. Read each paper yourself before you cite it.

## Root cause analysis with AI agents

| Paper | Problem | Method | Main result |
|---|---|---|---|
| [OpenRCA](https://proceedings.iclr.cc/paper_files/paper/2025/file/d29b8d53678015079e1d245c023e49d2-Paper-Conference.pdf) (Xu et al., ICLR 2025) | Can language models locate software failures? | 335 failure cases from three systems, about 68.5 GB of data | The best setup fully solved 11.34% of cases |
| [Why Do AI Agents Systematically Fail at Cloud Root Cause Analysis?](https://arxiv.org/abs/2602.09937) (Kim et al., 2026) | Earlier tests score the final answer but not the reasoning | 1,675 agent runs with five models, sorted into 12 failure types | Misread data and incomplete exploration were common in every model |
| [ORCA-bench](https://arxiv.org/abs/2607.28545) (Gong et al., 2026) | Are coding agents ready for on-call work? | 1,079 tasks from a test system | The best agent reached 25.3% on medium tasks and 10.0% on hard tasks |

## Understanding binaries with language models

| Paper | Problem | Method | Main result |
|---|---|---|---|
| [LLM4Decompile](https://arxiv.org/abs/2403.05286) (Tan et al., EMNLP 2024) | Output from tools such as Ghidra is hard to read and run | Open models with 1.3B to 33B parameters, trained to turn binaries into C | Outperformed GPT-4o and Ghidra on two benchmarks |
| [How Far Have We Gone in Binary Code Understanding Using LLMs](https://arxiv.org/abs/2404.09836) (Shang et al., 2024) | Compiled code loses names and comments | A benchmark for recovering function names and summarizing code | The authors see strong potential for language models |
| [BinSum](https://arxiv.org/abs/2312.09601) (Jin et al., 2023) | How well do language models summarize binaries? | A dataset of over 557,000 binary functions | Provides a large benchmark for this task |

## What this project takes from them

- AI agents still fail often at root cause analysis, so we count wrong answers and honest "not sure" answers separately.
- Compiled code loses names, so every function in Module B is called `target`.
- These papers use large, realistic data. This project is a small learning version, not a competitor.
