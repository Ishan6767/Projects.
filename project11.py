# Get decimal input from the user
decimal_num = int(input("Enter a decimal number: "))

# Convert to binary using the built-in bin() function
# bin() returns a string with a "0b" prefix, so it is removed using slicing [2:]
binary_num = bin(decimal_num)[2:]

# Print the result
print(f"The binary equivalent is: {binary_num}")
