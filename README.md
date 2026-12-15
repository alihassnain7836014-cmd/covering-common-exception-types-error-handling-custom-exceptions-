# Python Exception Handling Guide

A beginner-friendly guide to understanding and practicing exception handling in Python.

## What is exception handling?

An exception is an error that interrupts the normal flow of a program. Python uses `try`, `except`, `else`, and `finally` to help programs handle errors gracefully instead of crashing unexpectedly.

## Project files

- `exception_types.py` — examples of common built-in exceptions.
- `custom_exceptions.py` — how to create and raise your own exception.
- `practice_questions.py` — small exercises to test your understanding.

## Run the examples

Make sure Python 3 is installed. Open a terminal in this folder and run:

```bash
python exception_types.py
python custom_exceptions.py
python practice_questions.py
```

Some examples intentionally trigger errors; they catch and explain those errors so the program can continue.

## Main exception types covered

| Exception | When it commonly happens |
|---|---|
| `ZeroDivisionError` | Dividing a number by zero |
| `ValueError` | A value has the wrong format |
| `TypeError` | An operation uses an incompatible type |
| `IndexError` | Accessing a list position that does not exist |
| `KeyError` | Accessing a missing dictionary key |
| `NameError` | Using a variable that has not been defined |
| `AttributeError` | Accessing an attribute that an object does not have |
| `FileNotFoundError` | Opening a file that does not exist |
| `ModuleNotFoundError` | Importing a module that Python cannot find |
| `RecursionError` | Exceeding Python's recursion limit |
| `AssertionError` | An assertion condition is false |

## Basic structure

```python
try:
    number = int(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("Please enter a valid integer.")
except ZeroDivisionError:
    print("You cannot divide by zero.")
else:
    print("Result:", result)
finally:
    print("Program finished.")
```

## Learning goals

After completing this project, you should be able to:

1. Explain what an exception is.
2. Recognize common Python exceptions.
3. Handle errors with `try` and `except`.
4. Use `else` and `finally`.
5. Create a custom exception.
6. Practice debugging simple programs.

## Credits

This is an original beginner learning guide, independently written and organized. It was inspired by the topic of Python exception handling and is not a copy of another repository.
