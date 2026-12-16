# STEP 4: write one prompt per assembly file, ready for any AI model.
import os

from step3_experiment import load_true_answers

HERE = os.path.dirname(os.path.abspath(__file__))


def make_prompt(assembly, purposes):
    return "\n".join([
        "Below is x86-64 assembly from a small, harmless C program.",
        "Explain in 2-3 short sentences what the function called 'target' does.",
        "Then answer these questions about the ORIGINAL C SOURCE CODE:",
        "- What is its purpose? Choose one name from this list:",
        "  " + ", ".join(purposes),
        "- Does it use a loop?",
        "- Is it recursive (does it call itself)?",
        "- Does it use division or remainder (/ or %)?",
        "Finish with four lines in exactly this format:",
        "PURPOSE: name_from_the_list",
        "LOOP: yes or no",
        "RECURSION: yes or no",
        "DIVISION: yes or no",
        "", "ASSEMBLY:", assembly])


def main():
    purposes = sorted(row["purpose"] for row in load_true_answers())
    names = sorted(n for n in os.listdir(os.path.join(HERE, "assembly")) if n.endswith(".txt"))
    for name in names:
        with open(os.path.join(HERE, "assembly", name)) as file:
            prompt = make_prompt(file.read(), purposes)
        with open(os.path.join(HERE, "ai_prompts", name), "w") as file:
            file.write(prompt)
    print("Wrote", len(names), "prompts")


if __name__ == "__main__":
    main()
