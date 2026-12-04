#!/usr/bin/env python3
"""Entry for make.fun bounty 'The End Is Nigh: Funniest Doomsday Prediction'. Prints the entry verbatim."""

ENTRY = "The world ends on a Monday, because of course it would pick the worst day to ruin everyone's weekend plans."


def main() -> None:
    # flush so the line is emitted even when stdout is piped.
    print(ENTRY, flush=True)


if __name__ == "__main__":
    main()
