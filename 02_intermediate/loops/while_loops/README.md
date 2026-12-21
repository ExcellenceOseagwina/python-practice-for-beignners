# While-loop practice

[`counting.py`](counting.py) contains 25 active examples. Each example is
labelled and has comments describing its loop condition, counter, and stopping
point.

## Use one exercise at a time

Running the whole file runs every exercise in sequence. Several exercises ask
for keyboard input, so it may look as if the program has stopped while it is
waiting for an answer.

1. Find an exercise number in `counting.py`.
2. Read its task and comments; predict the output or input it expects.
3. Copy only that exercise into a separate `.py` file.
4. Run the copy and compare the result with your prediction.
5. Try a boundary value such as 0, 1, a negative number, or the loop limit.

## Concepts in the exercises

| Exercises | Concepts |
| --- | --- |
| 1–4 | Counters, loop conditions, countdowns, and running totals |
| 5–10 | Tables, divisibility, input checks, accumulators, and averages |
| 11–15 | `break`, `continue`, sentinel values, and conditional totals |
| 16–20 | Nested loops, grids, patterns, tables, and number pairs |
| 21–25 | Factorials, prime checks, maximum values, and digit counting |

## Trace each loop

- Check the condition before the first iteration. If it is false, the body
  runs zero times.
- Track the loop variable as it changes. Every path through the body should
  update a counter or reach a `break` when the loop needs to stop.
- A counter tracks how many times or matches occurred. An accumulator stores
  a running result such as a sum.
- A nested loop starts its inner counter again for each outer iteration.
- `break` exits the nearest loop; `continue` skips to that loop's next check.

These are introductory exercises, not production-ready input processors. The
examples use Python's built-in features and need no extra packages.
