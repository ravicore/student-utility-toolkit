
def percentage_calculator():
    total = float(input("Enter total marks: "))
    obtained = float(input("Enter obtained marks: "))

    if total <= 0 or obtained < 0 or obtained > total:
        print("Invalid marks!")
        return

    percentage = (obtained / total) * 100
    print(f"Your Percentage: {percentage:.2f}%")


def attendance_calculator():
    total = int(input("Total classes: "))
    attended = int(input("Classes attended: "))

    if total <= 0 or attended < 0 or attended > total:
        print("Invalid attendance!")
        return

    percentage = (attended / total) * 100
    print(f"Your Attendance: {percentage:.2f}%")


def simple_calculator():
    a = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    b = float(input("Enter second number: "))

    if operator == "+":
        print("Result:", a + b)
    elif operator == "-":
        print("Result:", a - b)
    elif operator == "*":
        print("Result:", a * b)
    elif operator == "/":
        if b == 0:
            print("Cannot divide by zero!")
        else:
            print("Result:", a / b)
    else:
        print("Invalid operator!")


def main():
    while True:
        print("\n===== STUDENT UTILITY TOOLKIT =====")
        print("1. Percentage Calculator")
        print("2. Attendance Calculator")
        print("3. Simple Calculator")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            percentage_calculator()
        elif choice == "2":
            attendance_calculator()
        elif choice == "3":
            simple_calculator()
        elif choice == "4":
            print("Thank you for using the toolkit!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()







ravicore
git remote add origin https://github.com/ravicore/student-utility-toolkit.git
git push -u origin main


git config --global user.name "Ravi Kumar"
git config --global user.email "raviofficial8298@gmail.com"