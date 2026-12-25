"""Simple interactive command-line calculator supporting basic arithmetic."""


# ── Arithmetic Operations ───────────────────────────────────────────────────

def add (x, y) :
    """Return the sum of x and y."""
    return x + y

def subtract(x, y):
    """Return the difference x minus y."""
    return x - y

def multiply(x, y):
    """Return the product of x and y."""
    return x * y

def divide(x, y):
    """Return x divided by y, or an error message if y is zero."""
    if y == 0:
        return 'Error: Division by zero'
    return x / y


# ── Interactive CLI Entry Point ─────────────────────────────────────────────

def main():
    """Prompt the user for an operation and two numbers, then print the result."""
    print('Simple Calculator')
    print('Select operation:')
    print('1. Add')
    print('2. Subtract')
    print('3. Multiply')
    print('4. Divide')

    choice = input('Enter choice (1/2/3/4): ')

    if choice in ['1', '2', '3', '4']:
        # Parse both operands as floats and exit early on invalid numeric input.
        try:
            num1 = float(input('Enter first number: '))
            num2 = float(input('Enter second number: '))
        except ValueError:
            print('Invalid input. Please enter numbers.')
            return

        if choice == '1':
            print('Result:', add(num1, num2))
        elif choice == '2':
            print('Result:', subtract(num1, num2))
        elif choice == '3':
            print('Result:', multiply(num1, num2))
        elif choice == '4':
            print('Result:', divide(num1, num2))
    else:
        print('Invalid choice')

if __name__ == '__main__':
    main()
