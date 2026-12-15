"""Examples of common Python exceptions.

Run with: python exception_types.py
Each example catches its expected exception so the script can continue.
"""

def show_example(title, action):
    print(f"\\n--- {title} ---")
    try:
        action()
    except Exception as error:
        print(f"Caught {type(error).__name__}: {error}")


def divide_by_zero():
    print(10 / 0)


def invalid_value():
    age = int("twenty")


def incompatible_types():
    print("Age: " + 21)


def invalid_list_index():
    names = ["Ali", "Sara"]
    print(names[5])


def missing_dictionary_key():
    student = {"name": "Ali"}
    print(student["grade"])


def undefined_variable():
    print(student_name)


def missing_attribute():
    number = 10
    number.append(5)


def missing_file():
    with open("file_that_does_not_exist.txt", "r", encoding="utf-8") as file:
        print(file.read())


def missing_module():
    import module_that_does_not_exist


def too_much_recursion():
    def repeat():
        return repeat()
    repeat()


def failed_assertion():
    score = 35
    assert score >= 50, "Score must be at least 50."


if __name__ == "__main__":
    examples = [
        ("ZeroDivisionError", divide_by_zero),
        ("ValueError", invalid_value),
        ("TypeError", incompatible_types),
        ("IndexError", invalid_list_index),
        ("KeyError", missing_dictionary_key),
        ("NameError", undefined_variable),
        ("AttributeError", missing_attribute),
        ("FileNotFoundError", missing_file),
        ("ModuleNotFoundError", missing_module),
        ("RecursionError", too_much_recursion),
        ("AssertionError", failed_assertion),
    ]

    for title, action in examples:
        show_example(title, action)

    print("\\nAll exception demonstrations completed.")
