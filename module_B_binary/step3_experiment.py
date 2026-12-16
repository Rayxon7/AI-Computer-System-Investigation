# STEP 3: compare the rules with the true answers from the C source code.
import csv
import os

from step2_analyze import analyze

HERE = os.path.dirname(os.path.abspath(__file__))
FACTS = ["loop", "recursion", "division"]


def load_true_answers():
    with open(os.path.join(HERE, "true_answers.csv")) as file:
        return list(csv.DictReader(file))


def main():
    programs = load_true_answers()
    summary = {}
    rows = []
    for level in ["O0", "O2"]:
        correct = {fact: 0 for fact in FACTS}
        for program in programs:
            path = os.path.join(HERE, "assembly", program["program"] + "_" + level + ".txt")
            found = analyze(path)
            for fact in FACTS:
                is_correct = found[fact] == program[fact]
                correct[fact] += is_correct
                rows.append([program["program"], program["purpose"], level, fact,
                             program[fact], found[fact], "correct" if is_correct else "wrong"])
        summary[level] = correct
        print(level, "correct out of", len(programs), correct)

    with open(os.path.join(HERE, "results", "results.csv"), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["program", "purpose", "level", "fact", "truth", "found", "result"])
        writer.writerows(rows)

    print("\nMistakes:")
    for row in rows:
        if row[-1] == "wrong":
            print(" ", row)
    return {"total": len(programs), "levels": summary}


if __name__ == "__main__":
    main()
