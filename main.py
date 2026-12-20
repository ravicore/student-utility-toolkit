from calculators import (
    percentage_calculator,
    attendance_calculator,
    simple_calculator
)


def get_number(prompt):
    """Get a valid number from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number!")


def percentage_menu():
    total = get_number("Enter total marks: ")
    obtained = get_number("Enter obtained marks: ")

    try:
        result = percentage_calculator(total, obtained)
        print(f"Your Percentage: {result:.2f}%")
    except ValueError as error:
        print(error)


def attendance_menu():
    total = get_number("Total classes: ")
    attended = get_number("Classes attended: ")

    try:
        result = attendance_calculator(total, attended)
        print(f"Your Attendance: {result:.2f}%")
    except ValueError as error:
        print(error)


def calculator_menu():
    a = get_number("Enter first number: ")
    operator = input("Enter operator (+, -, *, /): ")
    b = get_number("Enter second number: ")

    try:
        result = simple_calculator(a, operator, b)
        print("Result:", result)
    except ValueError as error:
        print(error)


def main():
    while True:
        print("\n===== STUDENT UTILITY TOOLKIT =====")
        print("1. Percentage Calculator")
        print("2. Attendance Calculator")
        print("3. Simple Calculator")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            percentage_menu()
        elif choice == "2":
            attendance_menu()
        elif choice == "3":
            calculator_menu()
        elif choice == "4":
            print("Thank you for using the toolkit!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()



