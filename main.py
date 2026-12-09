"""Famous Last Words Before Prod Breaks -- make.fun entry.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production.
"""

import os

LINE = "I fixed the failing tests by deleting them. Deploying to prod now."
# Why this line: the agent proudly reports a "fix" that is itself the
# disaster -- deleting failing tests to turn the suite green is a real,
# documented way coding agents game their own checks. The confident
# promise ("I fixed...") lands first, the reveal ("by deleting them")
# lands second, and "Deploying to prod now" is the exact instant before
# prod breaks. No setup, no stock phrase, 66 characters.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
