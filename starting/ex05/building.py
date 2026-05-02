"""Count categories of characters in a text given as arg or via stdin."""

import sys
import string


def count_chars(text: str) -> dict:
    """Return per-category counts for ``text``.

    The returned dict has the keys ``upper``, ``lower``, ``punct``,
    ``space`` and ``digit``.  Characters that match none of those
    categories are silently ignored from the per-category totals but
    still contribute to ``len(text)``.
    """
    counts = {"upper": 0, "lower": 0, "punct": 0, "space": 0, "digit": 0}
    punctuation = set(string.punctuation)
    for char in text:
        if char.isupper():
            counts["upper"] += 1
        elif char.islower():
            counts["lower"] += 1
        elif char.isdigit():
            counts["digit"] += 1
        elif char in punctuation:
            counts["punct"] += 1
        elif char.isspace():
            counts["space"] += 1
    return counts


def report(text: str) -> None:
    """Print the character category report for ``text``."""
    counts = count_chars(text)
    print(f"The text contains {len(text)} characters:")
    print(f"{counts['upper']} upper letters")
    print(f"{counts['lower']} lower letters")
    print(f"{counts['punct']} punctuation marks")
    print(f"{counts['space']} spaces")
    print(f"{counts['digit']} digits")


def get_text(args: list) -> str:
    """Return the text to analyse, either from CLI args or stdin."""
    assert len(args) <= 1, "more than one argument is provided"
    if len(args) == 1:
        return args[0]
    print("What is the text to count?")
    return sys.stdin.read()


def main() -> None:
    """Program entry point: parse args, gather input, print report."""
    try:
        text = get_text(sys.argv[1:])
        report(text)
    except AssertionError as error:
        print(f"AssertionError: {error}")
    except (KeyboardInterrupt, EOFError):
        print()


if __name__ == "__main__":
    main()
