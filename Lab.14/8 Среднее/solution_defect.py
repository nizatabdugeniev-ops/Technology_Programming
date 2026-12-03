def calculate(a, op, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Operands must be numbers")
    if not isinstance(op, str):
        raise ValueError("Operator must be a string")

    if op == '+':
        return a - b          # ДЕФЕКТ: сложение реализовано как вычитание
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ValueError("Division by zero")
        return a / b
    else:
        raise ValueError("Unknown operation")