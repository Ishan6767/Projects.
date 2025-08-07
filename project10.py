def count_digits(number):
    """
    Counts the number of digits in an integer.
    Handles both positive and negative numbers.
    """
    if number == 0:
        return 1  # Zero has one digit

    # Convert the number to a string and get its length
    # Use abs() to handle negative numbers correctly (e.g., -123 has 3 digits)
    return len(str(abs(number)))

# Example usage:
num1 = 12345
print(f"The number {num1} has {count_digits(num1)} digits.")

num2 = -987
print(f"The number {num2} has {count_digits(num2)} digits.")

num3 = 0
print(f"The number {num3} has {count_digits(num3)} digits.")

num4 = 5
print(f"The number {num4} has {count_digits(num4)} digits.")