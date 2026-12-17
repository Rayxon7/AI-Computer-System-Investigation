# Results

This file is created by `run_all.py`. Do not edit it by hand.

## Module A: root cause analysis

| Incidents | Method | correct | wrong | unsure, truth included | unsure, truth missed |
|---|---|---|---|---|---|
| all incidents (60) | simple rule | 46 | 13 | 0 | 1 |
| all incidents (60) | evidence agent | 54 | 1 | 5 | 0 |
| all logs available (34) | simple rule | 27 | 7 | 0 | 0 |
| all logs available (34) | evidence agent | 31 | 1 | 2 | 0 |
| one log missing (26) | simple rule | 19 | 6 | 0 | 1 |
| one log missing (26) | evidence agent | 23 | 0 | 3 | 0 |
| answered by AI (10) | AI model | 10 | 0 | 0 | 0 |

## Module B: binary understanding

| Method | Optimization | Programs | Purpose | Loop | Recursion | Division |
|---|---|---|---|---|---|---|
| simple rules | O0 | 20 | not attempted | 20 | 20 | 15 |
| simple rules | O2 | 20 | not attempted | 16 | 18 | 15 |
| AI model | O0 | 5 | 5 | 5 | 5 | 5 |
| AI model | O2 | 5 | 5 | 4 | 4 | 5 |
