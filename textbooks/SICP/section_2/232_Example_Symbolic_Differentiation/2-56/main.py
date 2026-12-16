def deriv(expr, variable):
    # Numbers differentiate to 0.
    if isinstance(expr, (int, float)):
        return 0

    # A variable differentiates to 1 if it matches; otherwise 0.
    if isinstance(expr, str):
        return 1 if expr == variable else 0

    if isinstance(expr, list) and len(expr) == 3:
        op, left, right = expr

        if op == "+":
            return ["+", deriv(left, variable), deriv(right, variable)]

        if op == "*":
            # d(a*b) = a*db + da*b
            return [
                "+",
                ["*", left, deriv(right, variable)],
                ["*", deriv(left, variable), right],
            ]

    raise ValueError(f"unknown expression: {expr!r}")


if __name__ == "__main__":
    print(deriv(["+", "x", 3], "x"))
