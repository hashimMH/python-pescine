import sys

from ft_filter import ft_filter


def main() -> None:
    """Parse ``N`` and a string from argv; print words with ``len(word) > N``.

    Expects exactly two arguments after the script name: an integer ``N`` and
    a string (typically quoted). Words are split on single spaces ``" "``.
    Raises ``AssertionError`` with message ``the arguments are bad`` when the
    argument count is wrong or ``N`` is not an integer.
    """
    if len(sys.argv) != 3:
        raise AssertionError("the arguments are bad")
    try:
        n = int(sys.argv[1])
    except ValueError:
        raise AssertionError("the arguments are bad")
    text = sys.argv[2]
    words = text.split(" ")
    result = [w for w in ft_filter(lambda w: len(w) > n, words)]
    print(result)


if __name__ == "__main__":
    try:
        main()
    except AssertionError as error:
        print(f"AssertionError: {error}")
