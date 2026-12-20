
def percentage_calculator(total, obtained):
    """Calculate percentage from total and obtained marks."""
    if total <= 0 or obtained < 0 or obtained > total:
        raise ValueError("Invalid marks!")

    return (obtained / total) * 100


def attendance_calculator(total, attended):
    """Calculate attendance percentage."""
    if total <= 0 or attended < 0 or attended > total:
        raise ValueError("Invalid attendance!")

    return (attended / total) * 100


def simple_calculator(a, operator, b):
    """Perform a basic arithmetic calculation."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        return a / b
    else:
        raise ValueError("Invalid operator!")
