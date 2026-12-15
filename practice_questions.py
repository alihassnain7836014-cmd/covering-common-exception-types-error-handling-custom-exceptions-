"""Small practice tasks for Python exception handling.

Try each task before checking the suggested solution below it.
"""


def safe_integer_conversion(value):
    """Return an integer, or None if conversion is not possible."""
    try:
        return int(value)
    except ValueError:
        return None


def safe_division(first, second):
    """Divide two values and handle invalid input and division by zero."""
    try:
        return float(first) / float(second)
    except ValueError:
        return "Please provide numeric values."
    except ZeroDivisionError:
        return "The second number cannot be zero."


def get_list_item(items, index):
    """Return an item, or a helpful message for an invalid index."""
    try:
        return items[index]
    except IndexError:
        return "That list position does not exist."


if __name__ == "__main__":
    print("Integer conversion:", safe_integer_conversion("42"))
    print("Invalid conversion:", safe_integer_conversion("hello"))
    print("Division:", safe_division("12", "3"))
    print("Division by zero:", safe_division("12", "0"))
    print("List item:", get_list_item(["Python", "Java"], 1))
    print("Invalid list item:", get_list_item(["Python", "Java"], 5))
