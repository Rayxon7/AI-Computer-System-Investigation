# STEP 2: read a log file and use one very simple rule.
# The rule: look only at the FIRST error and guess the first matching cause.
import os
import sys

from knowledge import CAUSES

HERE = os.path.dirname(os.path.abspath(__file__))


def read_log(path):
    """Return (available sources, list of errors). INFO lines are ignored."""
    sources = []
    errors = []
    with open(path) as file:
        for line in file:
            line = line.strip()
            if line.startswith("# sources:"):
                sources = line.replace("# sources:", "").replace(" ", "").split(",")
            elif line:
                time, source, level, message = line.split(" | ")
                if level == "ERROR":
                    errors.append((source, message))
    return sources, errors


def simple_rule(errors):
    """Return one cause, or None if there are no errors."""
    if not errors:
        return None
    first_error = errors[0]
    for cause in CAUSES:
        if first_error in CAUSES[cause]:
            return cause
    return None


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "logs", "incident_01.log")
    sources, errors = read_log(path)
    print("Errors found:", errors)
    print("Simple rule says:", simple_rule(errors))
