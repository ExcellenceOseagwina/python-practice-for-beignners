# Beginner course

Start with the first lesson below and work down the page. These programs
introduce one idea at a time; each lesson has runnable code and comments that
explain the important steps.

## 1. Values, variables, and output

Learn how to store information in names and display it with `print()`.

1. [`basics/print_variables.py`](basics/print_variables.py) — assign text and
   whole numbers, then print them.
2. [`basics/bool.py`](basics/bool.py) — store and display `True` and `False`.
3. [`basics/movie_rating.py`](basics/movie_rating.py) — recognize strings,
   integers, and decimal numbers.
4. [`basics/personal_profile_generator.py`](basics/personal_profile_generator.py)
   — combine related details in a profile.
5. [`basics/worker_details.py`](basics/worker_details.py) — use stored values
   in calculations and a formatted report.

**Ready to continue when:** You can point to an assignment, say what value it
stores, and predict what a related `print()` call displays.

## 2. Input and arithmetic

[`calculators/simple_calculator.py`](calculators/simple_calculator.py) asks
for two numbers and an operation. Notice that `input()` gives text and
`float()` converts that text to a number before arithmetic.

**Practice:** Try addition, subtraction, multiplication, and division. Also
try dividing by zero and entering an unsupported operator.

**Ready to continue when:** You can explain why the program converts the
number inputs and trace one calculation from input to output.

## 3. Decisions

[`games/simple_guessing_game.py`](games/simple_guessing_game.py) compares a
guess with a target. Read the `if`/`elif`/`else` branches in order and notice
that only one matching branch runs.

**Practice:** Try a guess below the target, above it, equal to it, and outside
the allowed range.

## 4. Repetition with a `for` loop

[`loops/for_loops/number_ranges.py`](loops/for_loops/number_ranges.py)
introduces `range()`, counting, countdowns, and number patterns. `range()`
stops before its final value, so check both endpoints in each example.

**Ready to continue when:** You can identify what value changes each time
through a loop and how many times the body runs.

## Running a lesson

Run commands from the repository root. For example:

```text
python 01_beginner/games/simple_guessing_game.py
```

Replace `python` with `py` or `python3` if needed. If a program requests
input, follow its prompt and enter the kind of value described in its comments.
