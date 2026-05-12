# Piscine Python — Module 0: Starting

Beginner exercises that introduce Python's data types, the standard library,
functions, command-line arguments, and the project's coding norm.

## Project rules

- Python **3.10**.
- **Explicit imports only** (e.g. `import sys`, never `from x import *`).
- **No global variables** (from ex05 onward, no code at all in the global
  scope — everything lives inside functions guarded by
  `if __name__ == "__main__":`).
- **Every function has a docstring** (`__doc__`) — required from ex05 onward.
- **No uncaught exceptions** — required from ex05 onward.
- Code must be **flake8-clean** (`pip install flake8`, then
  `python3 -m flake8 path/to/file.py`).

## Directory layout

```
starting/
├── ex00/Hello.py
├── ex01/format_ft_time.py
├── ex02/find_ft_type.py    (+ tester.py, not graded)
├── ex03/NULL_not_found.py  (+ tester.py, not graded)
├── ex04/whatis.py
├── ex05/building.py
└── ex06/
    ├── ft_filter.py
    └── filterstring.py
```

---

## ex00 — First Python script (`Hello.py`)

**Goal.** Modify the values inside a list, tuple, set, and dict so the four
`print` calls output the four greetings: `Hello World`, `Hello France`,
`Hello Paris`, `Hello 42Paris`.

**Key idea — mutability differs by type:**

| Type  | Mutable? | How we change it                              |
|-------|----------|------------------------------------------------|
| list  | yes      | `ft_list[1] = "World!"` — assign by index      |
| tuple | **no**   | rebuild it: `ft_tuple = (ft_tuple[0], "France!")` |
| set   | yes, but **no indexing** | `.remove(old)` + `.add(new)`        |
| dict  | yes      | `ft_dict["Hello"] = "42Paris!"` — assign by key |

**Run:**

```bash
cd ex00
python3 Hello.py | cat -e
```

> Note: a `set`'s print order can vary between runs because sets are
> unordered. Both `{'Hello', 'Paris!'}` and `{'Paris!', 'Hello'}` are correct.

---

## ex01 — First use of a package (`format_ft_time.py`)

**Goal.** Print the current time as Unix seconds (with thousand separators
and 4 decimals, then again in scientific notation), and the current date as
`Mon DD YYYY`.

**Key idea — Python f-string format specifiers:**

- `f"{x:,.4f}"` → comma-separated thousands, 4 decimals (`1,777,693,950.7969`)
- `f"{x:.2e}"` → scientific notation, 2 decimals (`1.78e+09`)
- `datetime.now().strftime("%b %d %Y")` → `May 02 2026`
  (`%b` = short month, `%d` = zero-padded day, `%Y` = 4-digit year)

**Run:**

```bash
cd ex01
python3 format_ft_time.py | cat -e
```

---

## ex02 — First Python function (`find_ft_type.py`)

**Goal.** Write `all_thing_is_obj(object) -> int` that prints what kind of
container/string was passed in and always returns `42`.

| Input        | Prints                                          |
|--------------|--------------------------------------------------|
| `list`       | `List : <class 'list'>`                          |
| `tuple`      | `Tuple : <class 'tuple'>`                        |
| `set`        | `Set : <class 'set'>`                            |
| `dict`       | `Dict : <class 'dict'>`                          |
| `str`        | `<value> is in the kitchen : <class 'str'>`      |
| anything else| `Type not found`                                 |

**Key idea — `isinstance` for type dispatch.** Each branch handles one
specific built-in type. Returning `42` always means callers can do
`print(all_thing_is_obj(10))` to see both the message and the return value.

**Run:**

```bash
cd ex02
python3 tester.py | cat -e          # full demo
python3 find_ft_type.py | cat -e    # must produce no output
```

---

## ex03 — Null detection (`NULL_not_found.py`)

**Goal.** Write `NULL_not_found(object) -> int` that recognises Python's
various "null-ish" values, prints what it found, returns `0` on a hit and
`1` on an unknown type.

| Input        | Prints                                  |
|--------------|------------------------------------------|
| `None`       | `Nothing: None <class 'NoneType'>`       |
| `float NaN`  | `Cheese: nan <class 'float'>`            |
| `0` (int)    | `Zero: 0 <class 'int'>`                  |
| `""`         | `Empty: <class 'str'>`                   |
| `False`      | `Fake: False <class 'bool'>`             |
| anything else| `Type not Found` (returns `1`)           |

**Three subtle traps and how the code dodges them:**

1. **NaN without `import math`.** The check `object != object` uniquely
   identifies `NaN` because `NaN` is the only Python value that isn't equal
   to itself.
2. **`bool` before `int`.** `bool` is a subclass of `int`
   (`isinstance(False, int) is True`, `False == 0`), so `False` would be
   wrongly classified as `Zero` if `int` were checked first.
3. **Empty-string formatting.** The expected output is
   `Empty: <class 'str'>` — only one space. Using the same f-string template
   as the other branches would produce two spaces (`:` + space + empty
   value + space + class), so this branch uses its own template.

**Run:**

```bash
cd ex03
python3 tester.py | cat -e
python3 NULL_not_found.py | cat -e   # must produce no output
```

---

## ex04 — The Even and the Odd (`whatis.py`)

**Goal.** Take exactly one CLI argument, decide whether it's odd or even.

| Invocation                  | Output                                              |
|-----------------------------|------------------------------------------------------|
| `python3 whatis.py 14`      | `I'm Even.`                                          |
| `python3 whatis.py -5`      | `I'm Odd.`                                           |
| `python3 whatis.py`         | (no output)                                          |
| `python3 whatis.py 0`       | `I'm Even.`                                          |
| `python3 whatis.py Hi!`     | `AssertionError: argument is not an integer`         |
| `python3 whatis.py 13 5`    | `AssertionError: more than one argument is provided` |
| `python3 whatis.py 3.14`    | `AssertionError: argument is not an integer`         |

**Key ideas:**

- **`assert` + `try/except AssertionError`** so we get the clean
  `AssertionError: <message>` line instead of a Python traceback.
- **`int(arg)`** is the integer test: it raises `ValueError` on `"Hi!"` *and*
  on `"3.14"` (because `int()` only accepts integer literals). We catch
  `ValueError` and re-raise it as `AssertionError("argument is not an integer")`
  so the same handler formats both error cases.
- **Negative numbers**: `-5 % 2 == 1` in Python (modulo always returns a
  non-negative result for a positive divisor), so `-5` correctly prints
  `I'm Odd.`.

**Run:**

```bash
cd ex04
python3 whatis.py 14
python3 whatis.py -5
```

---

## ex05 — First standalone program (`building.py`)

**Goal.** Read a string (from a CLI arg or, if none, from stdin) and report
how many characters fall into each category: upper-case letters, lower-case
letters, punctuation, spaces, digits, and the total length.

**Output format:**

```
The text contains <N> characters:
<U> upper letters
<L> lower letters
<P> punctuation marks
<S> spaces
<D> digits
```

**Key ideas:**

- **`sys.stdin.read()` over `input()`.** The subject says the carriage
  return counts as a space, and that `Ctrl+D` lets you avoid one. `input()`
  strips the trailing newline, so it can't satisfy that requirement.
  `sys.stdin.read()` reads everything up to EOF, including the `\n`.
- **Category dispatch:** for each character, check `isupper()`, `islower()`,
  `isdigit()`, then membership in `string.punctuation`, then `isspace()`.
  These categories don't overlap for ASCII, so the ordering is unambiguous.
- **Single-arg validation:** `assert len(args) <= 1` produces the
  `AssertionError: more than one argument is provided` line when the user
  passes too many arguments.
- **Robust error handling:** `KeyboardInterrupt` and `EOFError` from
  reading stdin are caught explicitly so the program never crashes with a
  traceback (required from ex05 onward).

**Run:**

```bash
cd ex05
python3 building.py "Some text on the command line."
# or interactively:
python3 building.py
# (program prints the prompt, you type your text, then press Ctrl+D)
```

**Lint:**

```bash
python3 -m flake8 ex05/building.py
```

---

## ex06 — Recoding `filter` (`ft_filter.py`, `filterstring.py`)

**Goal (Part 1).** Implement **`ft_filter(function, iterable)`** that behaves like
the built-in **`filter`**: same semantics as `filter.__doc__`, same docstring
(via `ft_filter.__doc__ = filter.__doc__`), and **no calls** to **`filter(...)`**.
The implementation must use **list comprehensions** (here: build the filtered
sequence with `[... for ... in ... if ...]`, then wrap with **`iter(...)`** so
callers get an **iterator**, like `filter`).

| Case | Behaviour |
|------|-----------|
| `function is None` | Yield items from `iterable` that are **truthy**. |
| `function` callable | Yield items `x` for which **`function(x)`** is truthy. |

**Goal (Part 2).** **`filterstring.py`** is a small CLI program that imports
`ft_filter`, takes **exactly two** arguments after the script name — an
**integer `N`** and a **string** — splits the string on **spaces** (`" "`),
and prints the list of words whose length is **strictly greater than `N`**.
It must use a **lambda**, **`ft_filter`**, and at least one **list
comprehension**.

| Invocation | Result |
|------------|--------|
| `python3 filterstring.py 3 "Hello my Friend"` | `['Hello', 'Friend']` |
| Wrong number of args, or `N` not an integer | `AssertionError: the arguments are bad` |

**Run:**

```bash
cd ex06
python3 -c "from ft_filter import ft_filter; print(list(ft_filter(lambda x: x % 2 == 0, range(5))))"
python3 filterstring.py 3 "Hello my Friend"
```

**Lint:**

```bash
python3 -m flake8 ex06/ft_filter.py ex06/filterstring.py
```

---

## Cheat-sheet: testing everything at once

```bash
# Run each exercise's expected demo
python3 ex00/Hello.py | cat -e
python3 ex01/format_ft_time.py | cat -e
( cd ex02 && python3 tester.py | cat -e )
( cd ex03 && python3 tester.py | cat -e )
python3 ex04/whatis.py 14
python3 ex05/building.py "Hello World!"
python3 ex06/filterstring.py 3 "Hello my Friend"

# Lint everything (only ex05 is required to be flake8-clean per the rules,
# but it's good practice to run it on all files)
python3 -m flake8 ex00 ex01 ex02 ex03 ex04 ex05 ex06
```
