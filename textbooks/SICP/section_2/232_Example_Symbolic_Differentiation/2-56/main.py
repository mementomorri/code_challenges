def make_sum(left, right):
    if left == 0:
        return right
    if right == 0:
        return left
    return ("+", left, right)


def make_product(left, right):
    if left == 0 or right == 0:
        return 0
    if left == 1:
        return right
    if right == 1:
        return left
    return ("*", left, right)


def make_power(base, exponent):
    if exponent == 0:
        return 1
    if exponent == 1:
        return base
    return ("**", base, exponent)


def derivative(expr, variable):
    if isinstance(expr, (int, float)):
        return 0

    if isinstance(expr, str):
        return 1 if expr == variable else 0

    if not isinstance(expr, tuple) or not expr:
        raise ValueError(f"Unknown expression: {expr!r}")

    operator, *operands = expr

    match operator, operands:
        case "+", [left, right]:
            return make_sum(
                derivative(left, variable),
                derivative(right, variable),
            )

        case "*", [left, right]:
            return make_sum(
                make_product(left, derivative(right, variable)),
                make_product(derivative(left, variable), right),
            )

        case "**", [base, exponent] if isinstance(exponent, (int, float)):
            return make_product(
                make_product(exponent, make_power(base, exponent - 1)),
                derivative(base, variable),
            )

        case _:
            raise ValueError(f"Unknown expression: {expr!r}")
