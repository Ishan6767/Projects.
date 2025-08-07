def calculate_power(base, exponent):
    """
    Calculates the power of a given number.

    Args:
        base (float or int): The base number.
        exponent (int): The exponent (n number of power).

    Returns:
        float or int: The result of base raised to the power of exponent.
    """
    return base ** exponent

if __name__ == "__main__":
    try:
        # Get input from the user for the base number
        num_base = float(input("Enter the base number: "))

        # Get input from the user for the exponent
        num_exponent = int(input("Enter the exponent (n number of power): "))

        # Calculate the power using the function
        result = calculate_power(num_base, num_exponent)

        # Display the result
        print(f"The result of {num_base} raised to the power of {num_exponent} is: {result}")

    except ValueError:
        print("Invalid input. Please enter valid numbers for base and exponent.")
    except Exception as e:
        print(f"An error occurred: {e}")
