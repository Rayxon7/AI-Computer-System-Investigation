# STEP 2: find facts in the assembly with three simple rules (no AI).
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def read_instructions(path):
    """Return a list of (address, command, rest of the line)."""
    instructions = []
    with open(path) as file:
        for line in file.read().splitlines()[1:]:  # skip the title line
            address, text = line.split(":", 1)
            parts = text.split(None, 1)
            if parts:
                rest = parts[1] if len(parts) > 1 else ""
                instructions.append((int(address, 16), parts[0], rest))
    return instructions


def analyze(path):
    facts = {"loop": "no", "recursion": "no", "division": "no"}
    for address, command, rest in read_instructions(path):
        # Rule 1: a jump BACK to an earlier address means a loop.
        if command.startswith("j") and "<target" in rest:
            destination = int(rest.split()[0], 16)
            if destination < address:
                facts["loop"] = "yes"
        # Rule 2: a function that calls itself is recursive.
        if command.startswith("call") and "<target" in rest:
            facts["recursion"] = "yes"
        # Rule 3: a division instruction means division.
        if command.startswith("div") or command.startswith("idiv"):
            facts["division"] = "yes"
    return facts


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "assembly", "program_01_O0.txt")
    print(os.path.basename(path), analyze(path))
