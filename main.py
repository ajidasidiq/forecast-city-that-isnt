#!/usr/bin/env python3
"""Writes one funny weather forecast for the city of Sloshville.

The program takes no input and no arguments: it writes a single line,
at most 120 characters, to /output/entry.txt, in the flat phrasing of
an official weather bulletin that then breaks its own promise.
"""

import os

FORECAST = (
    "Forecast for Sloshville: rain, then more rain, then a brief "
    "sunny spell nobody trusts, then rain again out of spite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORECAST)


if __name__ == "__main__":
    main()
