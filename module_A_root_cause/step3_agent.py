# STEP 3: the evidence agent.
# It starts with every cause as a suspect and removes suspects step by step.
# It does NOT use an AI model. It shows the reasoning that we later ask an AI to do.
import os
import sys

from knowledge import CAUSES
from step2_simple_rule import read_log

HERE = os.path.dirname(os.path.abspath(__file__))


def investigate(sources, errors):
    """Return (suspects, list of explanation steps)."""
    suspects = set(CAUSES)
    steps = []

    for error in errors:
        # Which causes can create this error?
        possible = {cause for cause in CAUSES if error in CAUSES[cause]}
        left = suspects & possible  # keep only causes in BOTH sets

        if left:
            suspects = left
            steps.append(f"'{error[1]}' ({error[0]} log) -> suspects: {sorted(suspects)}")
        else:
            # This error disagrees with the earlier evidence.
            steps.append(f"'{error[1]}' ({error[0]} log) -> CONFLICT, ignored")

    # Be honest about what we do not know.
    if len(suspects) > 1:
        steps.append("Not certain: more than one suspect is left.")
        for cause in sorted(suspects):
            for source, message in CAUSES[cause]:
                if source not in sources:
                    steps.append(f"The {source} log is missing. '{message}' would support {cause}.")
    return suspects, steps


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "logs", "incident_01.log")
    sources, errors = read_log(path)
    suspects, steps = investigate(sources, errors)
    for step in steps:
        print("-", step)
    print("Final suspects:", sorted(suspects))
