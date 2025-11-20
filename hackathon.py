#!/usr/bin/env python3

import argparse


def add_numbers(first: float, second: float) -> float:
    """
    Return the sum of the two provided numbers.
    """
    return first + second


def main() -> None:
    parser = argparse.ArgumentParser(description="Add two numbers.")
    parser.add_argument("first", type=float, help="First number")
    parser.add_argument("second", type=float, help="Second number")
    args = parser.parse_args()

    result = add_numbers(args.first, args.second)
    print(result)


if __name__ == "__main__":
    main()
