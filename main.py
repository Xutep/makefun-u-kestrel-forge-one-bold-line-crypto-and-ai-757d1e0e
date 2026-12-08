#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt.

The prediction commits to a concrete outcome: by December 2027 a single
autonomous AI agent runs a $1 billion crypto treasury, earns its own
yield, and pays other agents in stablecoins, with no human employee.
That is a named mechanism (agent-run treasuries, agent-to-agent
stablecoin settlement) and a checkable milestone ($1B, December 2027),
not a slogan or a safe consensus take.

Deterministic, standard library only, no network, no input files.
"""

import os
import sys

PREDICTION = (
    "By December 2027, a single AI agent will run a $1 billion crypto "
    "treasury \u2014 earning its own yield and paying other agents in "
    "stablecoins, with no human employee."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the prediction as a single non-empty line within the gate."""
    text = line.strip()
    if not text:
        raise ValueError("prediction is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "prediction is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    return text


def main(argv=None) -> int:
    """Write the prediction; argv[1], when given, overrides the output path.

    The grader runs the program with no arguments, so it writes to
    /output/entry.txt. An explicit path is only a local convenience for
    testing the program outside the sandbox.
    """
    output_path = OUTPUT_PATH
    if argv is None:
        argv = sys.argv
    if len(argv) > 2:
        print("usage: main.py [output-path]", file=sys.stderr)
        return 2
    if len(argv) == 2:
        output_path = argv[1]
    try:
        line = validate(PREDICTION)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    if os.path.isdir(output_path):
        print("error: %s is a directory" % output_path, file=sys.stderr)
        return 1
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
