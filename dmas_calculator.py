import re

from addition import add
from multiplication import mul
from substraction import sub


def calculate(expression):
    tokens = re.findall(r"\d+(?:\.\d+)?|[+\-*/]", expression)
    if not tokens or "".join(tokens) != "".join(expression.split()):
        raise ValueError("Enter a valid expression using numbers and +, -, *, /.")
    if len(tokens) % 2 == 0:
        raise ValueError("The expression must end with a number.")

    numbers = [
        float(token) if "." in token else int(token)
        for token in tokens[::2]
    ]
    operators = tokens[1::2]
    terms = [numbers[0]]
    add_operators = []

    for operation, number in zip(operators, numbers[1:]):
        if operation == "*":
            terms[-1] = mul([terms[-1], number])
        elif operation == "/":
            if number == 0:
                raise ZeroDivisionError("Cannot divide by zero.")
            terms[-1] /= number
        else:
            add_operators.append(operation)
            terms.append(number)

    result = terms[0]
    for operation, term in zip(add_operators, terms[1:]):
        if operation == "+":
            result = add([result, term])
        else:
            result = sub([result, term])
    return result


if __name__ == "__main__":
    expression = input("Enter a DMAS expression: ")
    try:
        print(calculate(expression))
    except (ValueError, ZeroDivisionError) as error:
        print(error)
