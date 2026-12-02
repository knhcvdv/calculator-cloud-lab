"""Small command-line calculator for Cloud Computing Lab 3."""

import argparse
from decimal import Decimal, InvalidOperation


def add(left: Decimal, right: Decimal) -> Decimal:
    return left + right


def subtract(left: Decimal, right: Decimal) -> Decimal:
    return left - right


def finite_decimal(value: str) -> Decimal:
    try:
        number = Decimal(value)
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError("expected a decimal number") from error
    if not number.is_finite():
        raise argparse.ArgumentTypeError("expected a finite number")
    return number


def main() -> None:
    operations = {"add": add, "subtract": subtract}
    parser = argparse.ArgumentParser(description="Add or subtract two decimal numbers.")
    parser.add_argument("operation", choices=operations)
    parser.add_argument("left", type=finite_decimal)
    parser.add_argument("right", type=finite_decimal)
    args = parser.parse_args()
    print(operations[args.operation](args.left, args.right))


if __name__ == "__main__":
    main()
