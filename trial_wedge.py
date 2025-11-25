#!/usr/bin/env python3
"""Trial Wedge Application - Prints a trial wedge pattern."""


def print_wedge(height: int = 5) -> str:
    """
    Generate and print a trial wedge pattern.

    Args:
        height: The height of the wedge pattern (number of rows).

    Returns:
        The wedge pattern as a string.
    """
    if height < 1:
        raise ValueError("Height must be at least 1")

    lines = []
    for i in range(1, height + 1):
        spaces = " " * (height - i)
        stars = "*" * (2 * i - 1)
        lines.append(f"{spaces}{stars}")

    return "\n".join(lines)


def print_inverted_wedge(height: int = 5) -> str:
    """
    Generate and print an inverted trial wedge pattern.

    Args:
        height: The height of the wedge pattern (number of rows).

    Returns:
        The inverted wedge pattern as a string.
    """
    if height < 1:
        raise ValueError("Height must be at least 1")

    lines = []
    for i in range(height, 0, -1):
        spaces = " " * (height - i)
        stars = "*" * (2 * i - 1)
        lines.append(f"{spaces}{stars}")

    return "\n".join(lines)


def main() -> None:
    """Main function to demonstrate the trial wedge patterns."""
    print("=== Trial Wedge Example ===\n")

    print("Regular Wedge (height=5):")
    print(print_wedge(5))
    print()

    print("Inverted Wedge (height=5):")
    print(print_inverted_wedge(5))
    print()

    print("Diamond Pattern (height=4):")
    print(print_wedge(4))
    print(print_inverted_wedge(4))


if __name__ == "__main__":
    main()
