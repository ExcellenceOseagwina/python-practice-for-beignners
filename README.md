# Python Practice for Beginners

This repository is a practical, step-by-step Python course for people starting
from the beginning. It uses small programs to explain how Python stores
information, accepts input, makes decisions, repeats work, and organizes
reusable instructions. The explanations are written as comments inside the
Python files, next to the code they describe.

The examples use Python 3 and its standard library. No extra packages are
needed. Work through the learning path in order, even when a lesson is stored
in a folder marked `02_intermediate` or `03_advanced`: those folder names group
topics and do not mean you must skip earlier stages.

## How to study each lesson

For each file, read the comments from the top before running the program. Then:

1. Say what you think the program will display or ask you to enter.
2. Run it from the repository root using the command shown below.
3. Compare what happened with your prediction.
4. Change one input or value and explain how the result changes.
5. Try a similar problem without looking at the example.

Some files contain several exercises in one script. Read their comments to
find out whether the whole file is interactive; for focused practice, copy one
exercise into a temporary file and run it there.

## Before you begin

- Install Python 3 from [python.org](https://www.python.org/downloads/).
- Use a text editor such as Visual Studio Code, or another editor you know.
- Open a terminal in this repository's root folder.
- Check the installation with `python --version`. Depending on your system,
  `python3 --version` or `py --version` may be the correct command.

Run a lesson from the repository root like this:

```bash
python 01_beginner/basics/print_variables.py
```

On systems that use `python3`, replace `python` with `python3`.

## Course learning path

Each stage builds on ideas from the previous one. Read the linked files in the
listed order. A readiness check describes what you should be able to explain
before continuing.

### 1. Displaying information and storing values

Start by seeing how Python runs instructions from top to bottom, displays
results with `print()`, and remembers information using variables. Learn the
difference between text (a string), whole numbers (integers), decimal numbers
(floats), and true/false values (Booleans).

1. [`print_variables.py`](01_beginner/basics/print_variables.py) — variables,
   strings, integers, and displaying values.
2. [`bool.py`](01_beginner/basics/bool.py) — the `True` and `False` values.
3. [`movie_rating.py`](01_beginner/basics/movie_rating.py) — several data
   types and a simple profile.
4. [`personal_profile_generator.py`](01_beginner/basics/personal_profile_generator.py)
   — storing related details and joining text with converted numbers.
5. [`worker_details.py`](01_beginner/basics/worker_details.py) — reusing
   stored values in calculations and a formatted report.

**Ready to continue when:** You can point to a variable, tell what kind of
value it stores, and describe what its `print()` statement will display.

### 2. Reading input and calculating

Programs can ask a person for information with `input()`. Input arrives as
text, so a program must convert it with `int()` for whole numbers or `float()`
for numbers that may contain a decimal point before doing arithmetic. Learn
addition, subtraction, multiplication, division, and percentage calculations.

1. [`simple_calculator.py`](01_beginner/calculators/simple_calculator.py) —
   reading two numbers and an operation; converting input; calculating.
2. [`bill_split_calc.py`](02_intermediate/calculators/bill_split_calc.py) —
   percentage, total cost, and sharing a bill.

The calculator and bill splitter expect valid numeric input. The bill splitter
also expects a group size greater than zero. Invalid text or zero people can
produce an error; handling errors is a later study topic.

**Ready to continue when:** You can explain why `input()` needs conversion
before arithmetic and work through a simple calculation by hand.

### 3. Making decisions with conditions

Comparisons such as `>`, `<`, and `==` produce Boolean values. An `if`/`elif`/
`else` structure uses those values to choose which instructions run. Learn to
check ranges, combine conditions with `and` and `or`, and order grade bands
from the highest threshold down.

1. [`simple_guessing_game.py`](01_beginner/games/simple_guessing_game.py) —
   compare a guess with a target and check its range.
2. [`student_grade_calculator.py`](02_intermediate/conditionals/student_grade_calculator.py)
   — ordered grade bands and a report.
3. [`simple_student_result_mang_system.py`](02_intermediate/conditionals/simple_student_result_mang_system.py)
   — several inputs, score validation, averages, and nested decisions.
4. [`cyber_access_checker.py`](02_intermediate/cybersecurity/cyber_access_checker.py)
   — conditions combined in a fictional access-checking exercise.
5. [`login_access_simulator.py`](02_intermediate/conditionals/login_access_simulator.py)
   — nested choices and checking empty fields.
6. [`cybersecurity_risk_classifier.py`](02_intermediate/cybersecurity/cybersecurity_risk_classifier.py)
   — multiple answers combined into a simplified category.

The guessing game contains two decision sections that assign the same message
variable. Read its comments carefully and trace which assignment happens last.
This is useful practice for following the order of execution.

**Ready to continue when:** You can trace a sample value through the branches
and explain why one branch runs while the others do not.

### 4. Repeating instructions with loops

A loop runs a block of indented instructions repeatedly. A `for` loop is useful
when processing a known sequence, while a `while` loop continues as long as a
condition remains true. Counters track how many times something happens;
accumulators keep a running total. The remainder operator `%` helps classify
numbers as even or odd.

1. [`number_ranges.py`](01_beginner/loops/for_loops/number_ranges.py) —
   `range()`, counting, countdowns, patterns, and number categories.
2. [`totals_and_counts.py`](02_intermediate/loops/for_loops/totals_and_counts.py)
   — counting matches and accumulating values.
3. [`conditions.py`](02_intermediate/loops/for_loops/conditions.py) —
   applying conditions while a loop processes numbers.
4. [`counting.py`](02_intermediate/loops/while_loops/counting.py) —
   condition-controlled repetition, input, nested loops, `break`, and
   `continue`. See its [practice guide](02_intermediate/loops/while_loops/README.md)
   before running the full file; some exercises request input.

**Ready to continue when:** You can explain how a loop stops, identify its
repeated block, and use a counter or running total to summarize values.

### 5. Combining ideas in small programs

Once you know variables, input, calculations, and conditions, look at small
programs that combine them. These are practice projects: read the comments to
trace each step and remember that the themed simulations are for learning,
not real-world services.

- [`game_profile.py`](02_intermediate/games/game_profile.py) — collect and
  display related details.
- [`cyber_profile_gen.py`](02_intermediate/cybersecurity/cyber_profile_gen.py)
  — assemble a profile from user input.
- [`electricity_bill_calculator.py`](02_intermediate/calculators/electricity_bill_calculator.py)
  — choose a usage band, calculate a charge, and display a report.
- [`simple_atm_simulator.py`](02_intermediate/simulations/simple_atm_simulator.py)
  — practise menu choices, balances, and arithmetic in a console simulation.

The ATM and login/access examples do not connect to real accounts or provide
secure authentication. Do not enter real passwords, financial information, or
other private details.

### 6. Reusable instructions with functions

Functions let you give a named group of instructions and reuse it. Learn how a
definition differs from a call, how parameters receive arguments, and how
`return` sends a result back to the caller. Then study default parameters,
`*args` for extra positional values, and `**kwargs` for extra named values.

Read [`functions.py`](03_advanced/functions.py) section by section. Its
examples and challenges are written as comments, so running the file by itself
does not execute them. To practise, copy one complete example into a scratch
file, remove the leading comment marks there, and run that copy. The final
lesson shows how one function can call another.

**Ready to continue when:** You can write a small function, call it with
different values, and explain the difference between printing and returning a
result.

### 7. Lists — next lesson

Lists are the next topic after functions. The [`list.py`](03_advanced/list.py)
file is a placeholder for that lesson. Leave it as a placeholder until the
list lesson is ready; the advanced roadmap describes later study topics.

### Later topics

These are future directions, not lessons with completed practice files yet:

- Collections and data projects: lists, tuples, dictionaries, sets, and
  comprehensions.
- Reliable programs: error handling, files, modules, testing, and debugging.
- Object-oriented programming: classes, objects, attributes, and methods.

See the [advanced roadmap](03_advanced/README.md) for plain-language topic
sequences and project ideas. Treat each topic as a new stage after you have
practised the available lessons.

## Repository map

```text
01_beginner/       First values, input, calculations, decisions, and loops
02_intermediate/   More conditions, loop practice, and combined projects
03_advanced/       Functions and the next-topic placeholder
README.md          This course path and study guide
```

Folders group related exercises. The course path above is the recommended
order, even when a lesson's folder label suggests a different level.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
