# STEP 5: write one prompt per incident, ready for any AI model.
import os

from knowledge import CAUSES

HERE = os.path.dirname(os.path.abspath(__file__))


def make_prompt(log_text):
    lines = ["You are investigating a computer system failure.",
             "Possible root causes and the errors they create:"]
    for cause, problems in CAUSES.items():
        lines.append(f"- {cause}: " + "; ".join(f"{m} ({s} log)" for s, m in problems))
    lines += ["",
              "Some errors may be missing or unrelated. A log source may be missing too.",
              "Explain your reasoning in 2-3 short sentences.",
              "If you are not certain, name every cause that is still possible.",
              "Finish with one line in exactly this format:",
              "ANSWER: cause_name, cause_name",
              "", "LOG:", log_text]
    return "\n".join(lines)


def main():
    names = sorted(n for n in os.listdir(os.path.join(HERE, "logs")) if n.endswith(".log"))
    for name in names:
        with open(os.path.join(HERE, "logs", name)) as file:
            prompt = make_prompt(file.read())
        with open(os.path.join(HERE, "ai_prompts", name.replace(".log", ".txt")), "w") as file:
            file.write(prompt)
    print("Wrote", len(names), "prompts")


if __name__ == "__main__":
    main()
