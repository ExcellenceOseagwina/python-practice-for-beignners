# Python Practice for Beginners

A hands-on path through Python fundamentals, with small programs you can read,
run, change, and learn from. Lessons use Python 3 and its standard library;
there are no extra packages to install.

The numbered folders group lessons by level. Follow the course path below in
order: some intermediate folders reinforce ideas introduced in the beginner
stage, and the advanced folder begins with functions.

## Getting started

1. Install [Python 3](https://www.python.org/downloads/).
2. Open this project folder in a terminal.
3. Check that Python is available:

   ```bash
   python --version
   ```

   Depending on your system, use `python3 --version` or `py --version`.
4. Run a lesson from the project folder. For example:

   ```bash
   python 01_beginner/basics/print_variables.py
   ```

Replace `python` with `python3` if that is the command for your installation.

## How to work through a lesson

Read the comments and predict what the program will do before running it.
Then run it, compare the result with your prediction, change one value or
input, and explain what changed. Finish by trying a similar problem yourself.

Some files contain several exercises or ask for keyboard input. Read the
file-specific instructions before running a whole script. For focused
practice, copy one exercise into a temporary file and run that copy.

## Learning path

### 1. Values, variables, and output

Learn how Python runs instructions, stores values, and displays information.

- [`print_variables.py`](01_beginner/basics/print_variables.py) — variables,
  strings, integers, and `print()`.
- [`bool.py`](01_beginner/basics/bool.py) — `True` and `False` values.
- [`movie_rating.py`](01_beginner/basics/movie_rating.py) — basic data types.
- [`personal_profile_generator.py`](01_beginner/basics/personal_profile_generator.py)
  — related details and combining text with numbers.
- [`worker_details.py`](01_beginner/basics/worker_details.py) — calculations
  with stored values and a formatted report.

**Ready to move on when:** You can identify a variable's value and type, and
predict what a `print()` statement displays.

### 2. Input and calculations

Use `input()` to get text from a person, convert numeric text with `int()` or
`float()`, and perform arithmetic.

- [`simple_calculator.py`](01_beginner/calculators/simple_calculator.py) —
  two numbers, operations, and input conversion.
- [`bill_split_calc.py`](02_intermediate/calculators/bill_split_calc.py) —
  percentages, totals, and splitting a cost.

These examples expect valid numbers; the bill splitter also expects a group
size greater than zero.

**Ready to move on when:** You can explain why input needs conversion before
numeric calculations and work out a simple result by hand.

### 3. Decisions and conditions

Use comparisons and `if`/`elif`/`else` to choose which code runs. Pay attention
to condition order and to combining checks with `and` and `or`.

- [`simple_guessing_game.py`](01_beginner/games/simple_guessing_game.py) —
  compare a guess with a target.
- [`student_grade_calculator.py`](02_intermediate/conditionals/student_grade_calculator.py)
  — ordered grade bands.
- [`simple_student_result_mang_system.py`](02_intermediate/conditionals/simple_student_result_mang_system.py)
  — multiple scores, validation, and averages.
- [`cyber_access_checker.py`](02_intermediate/cybersecurity/cyber_access_checker.py)
  — combined conditions in a fictional access exercise.
- [`login_access_simulator.py`](02_intermediate/conditionals/login_access_simulator.py)
  — nested choices and empty-field checks.
- [`cybersecurity_risk_classifier.py`](02_intermediate/cybersecurity/cybersecurity_risk_classifier.py)
  — combine answers into a simplified category.

**Ready to move on when:** You can trace a sample value through the branches
and explain why a particular branch runs.

### 4. Repetition with loops

Use `for` loops for sequences and `while` loops for condition-controlled
repetition. Practise counters, running totals, and conditions inside loops.

- [`number_ranges.py`](01_beginner/loops/for_loops/number_ranges.py) —
  `range()`, counting, countdowns, and number patterns.
- [`totals_and_counts.py`](02_intermediate/loops/for_loops/totals_and_counts.py)
  — counters and accumulated totals.
- [`conditions.py`](02_intermediate/loops/for_loops/conditions.py) — apply
  conditions while processing numbers.
- [`counting.py`](02_intermediate/loops/while_loops/counting.py) — while
  loops, input, nested loops, `break`, and `continue`.

The while-loop file has many exercises, including interactive ones. Read its
[practice guide](02_intermediate/loops/while_loops/README.md) and choose one
exercise at a time.

**Ready to move on when:** You can identify what repeats, what changes on each
iteration, and what makes the loop stop.

### 5. Small programs that combine ideas

Use input, variables, calculations, and conditions together in console
projects.

- [`game_profile.py`](02_intermediate/games/game_profile.py) — collect and
  display related details.
- [`cyber_profile_gen.py`](02_intermediate/cybersecurity/cyber_profile_gen.py)
  — build a profile from input.
- [`electricity_bill_calculator.py`](02_intermediate/calculators/electricity_bill_calculator.py)
  — select a usage band and calculate a charge.
- [`simple_atm_simulator.py`](02_intermediate/simulations/simple_atm_simulator.py)
  — practise menu choices, balances, and arithmetic.

These are learning simulations. The ATM and access examples do not connect to
real accounts or provide secure authentication; do not enter real passwords
or financial details.

### 6. Reusable code with functions

Read [`functions.py`](03_advanced/functions.py) from top to bottom to learn
function definitions and calls, parameters and arguments, return values,
defaults, flexible arguments, scope, and composing functions.

The examples are commented out, so running the file does not execute them.
Copy a complete example to a temporary file, remove the comment marks in that
copy, and run it to practise.

**Ready to move on when:** You can write and call a small function with
different inputs, and explain how `return` differs from `print()`.

### 7. Next: lists

Lists are the next planned lesson. [`list.py`](03_advanced/list.py) is a
placeholder; the lesson has not been written yet. See the
[advanced roadmap](03_advanced/README.md) for this and other future topics.

## Folder map

```text
01_beginner/
├── basics/        Values, variables, and output
├── calculators/   Input and arithmetic
├── games/         A first interactive project
└── loops/         For-loop practice
02_intermediate/
├── calculators/   More calculations
├── conditionals/  Decisions and validation
├── cybersecurity/ Fictional profile and access exercises
├── games/         Combined input and output
├── loops/         For-loop and while-loop practice
└── simulations/   A console ATM exercise
03_advanced/
├── functions.py   Function lessons and challenges
└── list.py        Placeholder for the next lesson
```

The folder tree groups lessons by level and topic. Follow the learning path
above for the recommended order across folders; the intermediate label is a
folder grouping, not a reason to skip the earlier steps.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
