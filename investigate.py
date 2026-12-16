# MAIN PROGRAM: choose a log investigation or a binary investigation.
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(ROOT, "module_A_root_cause"))
sys.path.append(os.path.join(ROOT, "module_B_binary"))

from step2_analyze import analyze
from step2_simple_rule import read_log, simple_rule
from step3_agent import investigate


def log_investigation():
    number = input("Incident number (1-60): ").strip().zfill(2)
    path = os.path.join(ROOT, "module_A_root_cause", "logs", f"incident_{number}.log")
    if not os.path.exists(path):
        print("No such incident.")
        return
    sources, errors = read_log(path)
    print("\nLogs available:", ", ".join(sources))
    print("Simple rule says:", simple_rule(errors))
    print("Evidence agent:")
    suspects, steps = investigate(sources, errors)
    for step in steps:
        print("  -", step)
    print("Final suspects:", ", ".join(sorted(suspects)))


def binary_investigation():
    number = input("Program number (1-20): ").strip().zfill(2)
    for level in ["O0", "O2"]:
        path = os.path.join(ROOT, "module_B_binary", "assembly", f"program_{number}_{level}.txt")
        if not os.path.exists(path):
            print("No such program.")
            return
        print(f"\nCompiled with {level}:")
        for fact, value in analyze(path).items():
            print(f"  {fact}: {value}")
    print(f"\nNow compare with module_B_binary/programs/program_{number}.c")


def main():
    print("AI Computer System Investigation")
    print("1 - Log investigation (root cause analysis)")
    print("2 - Binary investigation (what does this program do?)")
    choice = input("Choose 1 or 2: ").strip()
    if choice == "1":
        log_investigation()
    elif choice == "2":
        binary_investigation()
    else:
        print("Please choose 1 or 2.")


if __name__ == "__main__":
    main()
