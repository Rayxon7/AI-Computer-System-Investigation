# STEP 5: score the AI answers saved in the ai_answers folder.
import os

from step3_experiment import load_true_answers

HERE = os.path.dirname(os.path.abspath(__file__))
QUESTIONS = ["purpose", "loop", "recursion", "division"]


def read_answer(text):
    """Turn lines like 'LOOP: yes' into {'loop': 'yes'}."""
    answer = {}
    for line in text.splitlines():
        line = line.replace("*", "").replace("`", "")
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip().lower()
            if key in QUESTIONS:
                answer[key] = value.strip().strip(".").lower()
    return answer


def main():
    summary = {}
    for level in ["O0", "O2"]:
        total = 0
        correct = {question: 0 for question in QUESTIONS}
        for program in load_true_answers():
            path = os.path.join(HERE, "ai_answers", program["program"] + "_" + level + ".txt")
            if not os.path.exists(path):
                continue
            total += 1
            with open(path, encoding="utf-8") as file:
                answer = read_answer(file.read())
            for question in QUESTIONS:
                correct[question] += answer.get(question) == program[question]
        if total:
            summary[level] = {"total": total, "correct": correct}
            print(level, "AI answers scored:", total, correct)
    if not summary:
        print("No AI answers yet. See README, section 'Add a real AI model'.")
        return None
    return summary


if __name__ == "__main__":
    main()
