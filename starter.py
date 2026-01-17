#!/usr/bin/env python3
"""starter.py — CS50 Week 0: "Starting from Scratch" starter template

This script demonstrates:
- simple input() / print() usage
- small helper functions with docstrings
- a pattern using main() so the file is easy to expand and test

Run:
    python starter.py

    Example interaction:
        What's your name? Alice
            Hello, Alice!

                Let's try adding two numbers.
                    Enter a number: 2
                        Enter another number: 3
                            2.0 + 3.0 = 5.0
"""

from typing import Any


def get_name() -> str:
    """Prompt the user for their name and return it (stripped of whitespace)."""
    # input() reads a line from the user; strip() removes surrounding whitespace
    return input("What's your name? ").strip()


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def add_numbers(a: float, b: float) -> float:
    """Return the sum of two numbers.

    Use floats so the function works with integer or decimal inputs.
    """
    return a + b


def main() -> None:
    """Main entry point for the script.

    This demonstrates input, output, and a simple computation.
    Expand by adding more functions or replacing input() with testable helpers.
    """
    # 1) Input example
    name = get_name()

    # 2) Output example
    print(greet(name))

    # 3) Simple computation example (ready to be expanded)
    print("\nLet's try adding two numbers.")
    try:
        x = float(input("Enter a number: "))
        y = float(input("Enter another number: "))
    except ValueError:
        print("That's not a valid number. Try again later.")
    else:
        print(f"{x} + {y} = {add_numbers(x, y)}")

    # 4) Expansion tips (comments only):
    # - Refactor input/output into small functions to make unit testing easier.
    # - Add tests using `unittest` or `pytest`.
    # - Add argument parsing with `argparse` for more flexible runs.


if __name__ == "__main__":
    main()

# Repository note: commit for Week 0 starter template.