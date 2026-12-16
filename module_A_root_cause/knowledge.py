# The "system map": every root cause and the problems it creates.
# Each problem is written as (log source, message).
# Change this table to make your own version of the project.

CAUSES = {
    "cooling_failure": [
        ("system", "cpu temperature high"),
        ("system", "cpu speed reduced"),
        ("app", "database slow"),
        ("app", "website timeout"),
    ],
    "disk_full": [
        ("system", "disk usage 100 percent"),
        ("app", "database slow"),
        ("app", "file save failed"),
        ("app", "website timeout"),
    ],
    "bad_update": [
        ("system", "service restarted"),
        ("app", "file save failed"),
        ("app", "website timeout"),
    ],
    "ddos_attack": [
        ("network", "traffic spike"),
        ("network", "connection limit reached"),
        ("app", "website timeout"),
    ],
    "brute_force_login": [
        ("network", "traffic spike"),
        ("system", "many failed logins"),
        ("app", "login page slow"),
    ],
    "malware_process": [
        ("system", "unknown process started"),
        ("system", "cpu temperature high"),
        ("network", "connection to unknown address"),
        ("app", "database slow"),
    ],
}

SOURCES = ["app", "network", "system"]
