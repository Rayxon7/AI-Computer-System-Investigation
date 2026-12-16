# Runs every experiment and writes the result tables to research/results.md
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(ROOT, "module_A_root_cause"))
sys.path.append(os.path.join(ROOT, "module_B_binary"))

import step1_make_logs
import step3_experiment
import step4_experiment
import step4_make_ai_prompts
import step5_make_ai_prompts
import step5_score_ai
import step6_score_ai


def main():
    print("=== MODULE A: root cause analysis ===")
    step1_make_logs.main()
    logs = step4_experiment.main()
    step5_make_ai_prompts.main()
    logs_ai = step6_score_ai.main()

    print("\n=== MODULE B: binary understanding ===")
    # step1_compile.py is not run here because it needs gcc.
    binary = step3_experiment.main()
    step4_make_ai_prompts.main()
    binary_ai = step5_score_ai.main()

    groups = step4_experiment.GROUPS
    text = ["# Results", "", "This file is created by `run_all.py`. Do not edit it by hand.", "",
            "## Module A: root cause analysis", "",
            "| Incidents | Method | " + " | ".join(groups) + " |",
            "|---|---|" + "---|" * len(groups)]
    for name, data in logs.items():
        for method in ["simple rule", "evidence agent"]:
            counts = " | ".join(str(data[method][g]) for g in groups)
            text.append(f"| {name} ({data['total']}) | {method} | {counts} |")
    if logs_ai:
        counts = " | ".join(str(logs_ai["groups"][g]) for g in groups)
        text.append(f"| answered by AI ({logs_ai['total']}) | AI model | {counts} |")
    else:
        text += ["", "AI model: not tested yet."]

    text += ["", "## Module B: binary understanding", "",
             "| Method | Optimization | Programs | Purpose | Loop | Recursion | Division |",
             "|---|---|---|---|---|---|---|"]
    for level, c in binary["levels"].items():
        text.append(f"| simple rules | {level} | {binary['total']} | not attempted | "
                    f"{c['loop']} | {c['recursion']} | {c['division']} |")
    if binary_ai:
        for level, data in binary_ai.items():
            c = data["correct"]
            text.append(f"| AI model | {level} | {data['total']} | {c['purpose']} | "
                        f"{c['loop']} | {c['recursion']} | {c['division']} |")
    else:
        text += ["", "AI model: not tested yet."]

    with open(os.path.join(ROOT, "research", "results.md"), "w") as file:
        file.write("\n".join(text) + "\n")
    print("\nSaved research/results.md")


if __name__ == "__main__":
    main()
