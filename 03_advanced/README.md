# Next Course Topics

Use this guide after the earlier lessons in the [main course](../README.md).
The functions lesson is available now. Lists are the next lesson to create;
the remaining sections are a suggested order for future study, not completed
lessons. Learn one idea at a time and explain it in your own words before
combining it with other ideas.

## Functions — available lesson

Open [`functions.py`](functions.py) and read its comments from the beginning.
It contains a sequence of small examples and challenges, all written as
comments. Running the file by itself does not execute the exercises. To
practise one, copy its complete example into a scratch file, remove the comment
marks in that copy, and run it.

Study in this order:

1. **Define and call:** `def` gives a reusable group of instructions a name.
   Defining it stores the instructions; calling the function runs them.
2. **Parameters and arguments:** parameters are the input names in a
   definition; arguments are the values supplied by a call.
3. **Return values:** `return` gives a result back to the calling code.
   `print()` displays information to a person. They serve different purposes.
4. **Defaults and named arguments:** a default is used when a caller leaves
   that argument out; a keyword argument names which parameter receives a
   value.
5. **Flexible arguments:** `*args` gathers extra positional arguments, while
   `**kwargs` gathers extra keyword arguments.
6. **Functions working together:** one function can call another to divide a
   larger task into smaller steps.

The final example shows an average function calling a total function. Copy the
complete example into a scratch file to run it; the course reference itself
keeps examples commented so learners can study without triggering every task.

**Practice:** Create a function that converts Celsius to Fahrenheit. Return
the answer, then print the returned values for a few temperatures.

## Lists — next lesson

Lists are the next topic in the course: they store multiple values in order so
the program can work with the values together or one at a time. The
[`list.py`](list.py) file is intentionally only a `# Next Topic` placeholder.
Keep it that way until the list lesson is planned.

**Future practice idea:** Store several expenses, then calculate their total
and average once list lessons have been added.

## Suggested future sequence

These topics do not have lesson files yet. The order below assumes the learner
has already practised the earlier course stages.

### Collections and sequence processing

After lists, study tuples and how to process a collection with a loop. A list
can change as a program runs; a tuple is commonly used for a fixed group of
values. Practise indexing, adding or removing list items, and checking how
many items are stored.

**Project idea:** Build an expense tracker that stores expenses, displays
them, and calculates a total and average.

### Dictionaries and sets

Dictionaries connect keys to values, such as a person's name to their phone
number. Sets hold unique values, which is useful when duplicates should count
only once.

1. Create a dictionary and read a value using its key.
2. Add, update, and remove entries; check whether a key exists.
3. Loop through dictionary keys and values using `.items()`.
4. Create sets and practise union, intersection, and difference.

**Project ideas:** Contact book, recipe organizer, or student records manager.

### Useful summaries and comprehensions

Use `sum()`, `min()`, `max()`, and `sorted()` to summarize or order data.
Comprehensions provide a compact way to build a new list from an existing
sequence; learn ordinary loops first so the compact form is easy to read.

**Practice:** Remove duplicate names, sort them, and report useful totals.

### Error handling

Programs often receive unexpected input. Learn to recognize an error message
and handle expected problems so a program can respond clearly.

1. Read a traceback to find the line and operation that failed.
2. Use `try` and `except` for expected errors such as non-numeric input.
3. Handle different expected errors separately.
4. Keep the `try` section focused on the operation that may fail.

**Project idea:** Improve a calculator so it can respond to invalid numeric
input and unsupported operations.

### Files and modules

Variables disappear when a program ends. Files can preserve information, and
modules let related Python code live in separate files.

1. Read and write text files using `with open(...)`.
2. Learn file paths and common file modes.
3. Import functions from another Python file.
4. Explore JSON for saving structured information.

**Project idea:** Save a contact book to a file and load it when the program
starts.

### Testing and debugging

Debugging means finding and correcting the cause of a problem. Testing means
checking that code behaves as expected for chosen inputs.

1. Reproduce a problem with a small example.
2. Try ordinary, boundary, and invalid inputs.
3. Start with Python's built-in `unittest` module.
4. Keep calculations separate from input and output when it makes them easier
   to check.

**Practice:** Test the grade boundaries in a student result program.

### Object-oriented programming

Classes describe a kind of thing; objects are individual examples of that
thing. An object can keep related data and behavior together.

1. Create a class and make objects from it.
2. Learn `self`, attributes, methods, and `__init__`.
3. Understand instance data and class data.
4. Study inheritance after practising simple classes; also learn composition,
   where one object uses or contains another.

**Project idea:** Model books and members in a small library program.

## Adding a future lesson

Keep each lesson focused on one main idea. Explain unfamiliar syntax and
important steps with comments beside the Python code, include a small
practice task, and update the [main course path](../README.md) so learners
know where the lesson belongs.
