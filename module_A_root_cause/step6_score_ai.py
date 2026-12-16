# STEP 6: score the AI answers saved in the ai_answers folder.
import os

from knowledge import CAUSES
from step4_experiment import count_groups, judge, load_true_causes

HERE = os.path.dirname(os.path.abspath(__file__))


def read_answer(text):
    """Find the last line that starts with ANSWER: and return the causes in it."""
    answer = set()
    for line in text.splitlines():
        line = line.strip().strip("*`").strip()
        if line.upper().startswith("ANSWER:"):
            names = line[len("ANSWER:"):].replace("*", "").replace("`", "").split(",")
            answer = {name.strip().strip(".").lower() for name in names}
    return answer & set(CAUSES)


def main():
    judgements = []
    for incident, true_cause in load_true_causes().items():
        path = os.path.join(HERE, "ai_answers", incident + ".txt")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as file:
                judgements.append(judge(read_answer(file.read()), true_cause))
    if not judgements:
        print("No AI answers yet. See README, section 'Add a real AI model'.")
        return None
    result = count_groups(judgements)
    print("AI answers scored:", len(judgements), result)
    return {"total": len(judgements), "groups": result}


if __name__ == "__main__":
    main()
