# My improved agent: every cause gets points instead of being removed.
import os

from knowledge import CAUSES
from step2_simple_rule import read_log
from step4_experiment import count_groups, judge, load_true_causes

HERE = os.path.dirname(os.path.abspath(__file__))


def count_points(errors):
    points = {}
    for cause in CAUSES:
        points[cause] = 0
        for error in errors:
            if error in CAUSES[cause]:
                points[cause] = points[cause] + 1
    return points


def choose_suspects(points):
    best = max(points.values())
    return {cause for cause in points if points[cause] == best}


if __name__ == "__main__":
    sources, errors = read_log(os.path.join(HERE, "logs", "incident_09.log"))
    points = count_points(errors)
    print("Incident 09 points:", points)
    print("Suspects:", choose_suspects(points))

    results = []
    for incident, true_cause in load_true_causes().items():
        sources, errors = read_log(os.path.join(HERE, "logs", incident + ".log"))
        suspects = choose_suspects(count_points(errors))
        results.append(judge(suspects, true_cause))
    print("All 60 incidents:", count_groups(results))