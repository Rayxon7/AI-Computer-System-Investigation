# STEP 4: test both methods on all incidents and count the results.
import csv
import os

from step2_simple_rule import read_log, simple_rule
from step3_agent import investigate

HERE = os.path.dirname(os.path.abspath(__file__))


def load_true_causes():
    with open(os.path.join(HERE, "true_causes.csv")) as file:
        return {row["incident"]: row["true_cause"] for row in csv.DictReader(file)}


def judge(suspects, true_cause):
    """Put one answer into one of four groups."""
    if len(suspects) == 1:
        return "correct" if true_cause in suspects else "wrong"
    return "unsure, truth included" if true_cause in suspects else "unsure, truth missed"


GROUPS = ["correct", "wrong", "unsure, truth included", "unsure, truth missed"]


def count_groups(judgements):
    return {group: judgements.count(group) for group in GROUPS}


def main():
    rows = []
    for incident, true_cause in load_true_causes().items():
        sources, errors = read_log(os.path.join(HERE, "logs", incident + ".log"))
        guess = simple_rule(errors)
        rule_answer = {guess} if guess else set()
        agent_answer, _ = investigate(sources, errors)
        rows.append({
            "incident": incident,
            "true_cause": true_cause,
            "all_logs_available": "yes" if len(sources) == 3 else "no",
            "rule_answer": " ".join(rule_answer),
            "rule_result": judge(rule_answer, true_cause),
            "agent_answer": " ".join(sorted(agent_answer)),
            "agent_result": judge(agent_answer, true_cause),
        })

    with open(os.path.join(HERE, "results", "results.csv"), "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    summary = {}
    for name, wanted in [("all incidents", ["yes", "no"]), ("all logs available", ["yes"]), ("one log missing", ["no"])]:
        part = [r for r in rows if r["all_logs_available"] in wanted]
        summary[name] = {
            "total": len(part),
            "simple rule": count_groups([r["rule_result"] for r in part]),
            "evidence agent": count_groups([r["agent_result"] for r in part]),
        }

    for name, data in summary.items():
        print(f"\n{name} ({data['total']})")
        print("  simple rule:   ", data["simple rule"])
        print("  evidence agent:", data["evidence agent"])
    return summary


if __name__ == "__main__":
    main()
