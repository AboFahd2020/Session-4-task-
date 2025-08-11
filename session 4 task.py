 #Prime Number Checker 


def is_prime(n):
    """Checks if a given number is prime"""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Examples:
print(is_prime(2))   # True
print(is_prime(15))  # False
print(is_prime(17))  # True

 #Custom Calculator 


def calculator(a, b, operation):
    """Perform the specified operation on a and b."""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Invalid operation"

# Examples:
print(calculator(10, 5, "add"))          # 15
print(calculator(10, 5, "subtract"))     # 5
print(calculator(10, 5, "multiply"))     # 50
print(calculator(10, 5, "divide"))       # 2.0

