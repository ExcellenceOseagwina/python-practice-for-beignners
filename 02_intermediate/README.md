# Intermediate course

Start this guide after completing the [beginner lessons](../01_beginner/README.md).
The programs combine familiar ideas and introduce more involved conditions,
loops, and small console projects.

## 1. Conditions and validation

1. [`conditionals/student_grade_calculator.py`](conditionals/student_grade_calculator.py)
   — check valid score ranges and select a grade.
2. [`conditionals/simple_student_result_mang_system.py`](conditionals/simple_student_result_mang_system.py)
   — validate several scores, calculate an average, and report a result.
3. [`conditionals/login_access_simulator.py`](conditionals/login_access_simulator.py)
   — practise nested choices and checking for empty text.
4. [`cybersecurity/cyber_access_checker.py`](cybersecurity/cyber_access_checker.py)
   — combine conditions to simulate a role-based access decision.
5. [`cybersecurity/cybersecurity_risk_classifier.py`](cybersecurity/cybersecurity_risk_classifier.py)
   — validate several scores and classify their total.

Check the order of the branches: a specific or invalid case may need to be
checked before a more general case.

## 2. More calculations

- [`calculators/bill_split_calc.py`](calculators/bill_split_calc.py) — find a
  tip, total, and equal share.
- [`calculators/electricity_bill_calculator.py`](calculators/electricity_bill_calculator.py)
  — select a usage rate and calculate a bill.

Before running these, read the input comments. The examples expect numeric
input, and the bill splitter needs a group size greater than zero.

## 3. Loop practice

- [`loops/for_loops/totals_and_counts.py`](loops/for_loops/totals_and_counts.py)
  — use counters and running totals.
- [`loops/for_loops/conditions.py`](loops/for_loops/conditions.py) — make
  decisions for each value in a loop.
- [`loops/while_loops/counting.py`](loops/while_loops/counting.py) — repeat
  while a condition is true, use `break` and `continue`, and practise nested
  loops.

The while-loop file has many exercises and several request input. Read its
[exercise guide](loops/while_loops/README.md), then run or copy one exercise at
a time rather than starting with the entire file.

**Ready to continue when:** You can explain the loop condition, what changes
on each pass, and what makes the loop finish.

## 4. Small console projects

- [`games/game_profile.py`](games/game_profile.py) — collect and display
  related details.
- [`cybersecurity/cyber_profile_gen.py`](cybersecurity/cyber_profile_gen.py)
  — combine profile values and a simple condition.
- [`simulations/simple_atm_simulator.py`](simulations/simple_atm_simulator.py)
  — use a menu choice, conditions, and arithmetic in a simulation.

These are practice programs, not real services. Do not enter real passwords
or financial details.

Run a lesson from the repository root, for example:

```text
python 02_intermediate/loops/for_loops/totals_and_counts.py
```
