def get_user_input():
    
    num1 = input("Enter first number (or 'exit' to quit): ")
    if num1.lower() == 'exit':
        return None, None, None

    op = input("Enter operator (+, -, *, /): ")
    if op.lower() == 'exit':
        return None, None, None

    num2 = input("Enter second number: ")
    if num2.lower() == 'exit':
        return None, None, None

    return num1, op, num2


def perform_operation(num1, op, num2):
    
    try:
        num1 = float(num1)
        num2 = float(num2)

        if op == '+':
            return num1 + num2
        elif op == '-':
            return num1 - num2
        elif op == '*':
            return num1 * num2
        elif op == '/':
            if num2 == 0:
                return "Error: Division by zero"
            return num1 / num2
        else:
            return "Error: Invalid operator"
    except ValueError:
        return "Error: Invalid number input"


def main():
    
    print("Welcome to Python CLI Calculator")
    while True:
        num1, op, num2 = get_user_input()
        if num1 is None:
            print("Exiting calculator. Goodbye!")
            break

        result = perform_operation(num1, op, num2)
        print(f"Result: {result}")



main()
