# STEP 1: create practice log files where we already know the true cause.
import csv
import os
import random

from knowledge import CAUSES, SOURCES

HERE = os.path.dirname(os.path.abspath(__file__))
NUMBER_OF_INCIDENTS = 60

NORMAL_MESSAGES = [
    ("system", "backup finished"),
    ("system", "user logged in"),
    ("network", "connection opened"),
    ("app", "page loaded"),
]


def make_incident(cause):
    """Return (available sources, list of events) for one incident."""
    # Sometimes one log source was never collected.
    available = list(SOURCES)
    if random.random() < 0.4:
        available.remove(random.choice(SOURCES))

    events = []
    for problem in CAUSES[cause]:
        # 15% of the problems are never written to the log.
        if random.random() > 0.15:
            events.append(("ERROR", problem))

    # 30% of incidents contain one unrelated, misleading error.
    if random.random() < 0.3:
        other_cause = random.choice(list(CAUSES))
        extra = ("ERROR", random.choice(CAUSES[other_cause]))
        events.insert(random.randint(0, len(events)), extra)

    # Normal messages that mean nothing.
    for _ in range(4):
        normal = ("INFO", random.choice(NORMAL_MESSAGES))
        events.insert(random.randint(0, len(events)), normal)

    # Remove events from the source that was not collected.
    events = [e for e in events if e[1][0] in available]
    return available, events


def main():
    random.seed(42)  # the same "random" data every time
    folder = os.path.join(HERE, "logs")
    labels = []

    for number in range(1, NUMBER_OF_INCIDENTS + 1):
        cause = random.choice(list(CAUSES))
        available, events = make_incident(cause)
        name = f"incident_{number:02d}"

        with open(os.path.join(folder, name + ".log"), "w") as file:
            file.write("# sources: " + ", ".join(available) + "\n")
            for second, (level, (source, message)) in enumerate(events):
                file.write(f"10:00:{second:02d} | {source} | {level} | {message}\n")
        labels.append([name, cause])

    with open(os.path.join(HERE, "true_causes.csv"), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["incident", "true_cause"])
        writer.writerows(labels)

    print("Created", NUMBER_OF_INCIDENTS, "log files in", folder)


if __name__ == "__main__":
    main()
