"""A simple example of defining and using a custom exception."""


class InsufficientBalanceError(Exception):
    """Raised when a withdrawal is greater than the available balance."""


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than zero.")

    if amount > balance:
        raise InsufficientBalanceError(
            f"Requested {amount}, but available balance is {balance}."
        )

    return balance - amount


if __name__ == "__main__":
    current_balance = 5000

    try:
        updated_balance = withdraw(current_balance, 6500)
    except InsufficientBalanceError as error:
        print("Withdrawal declined:", error)
    except ValueError as error:
        print("Invalid amount:", error)
    else:
        print("Withdrawal successful.")
        print("Remaining balance:", updated_balance)
    finally:
        print("Transaction attempt finished.")
