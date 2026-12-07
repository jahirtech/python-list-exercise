# Write a Python program to find the product of only the odd numbers in a list
def product_of_odds(numbers):
    product = 1
    has_odd = False  # Flag to check if there are any odd numbers

    for num in numbers:
        if num % 2 != 0:  # Check if the number is odd
            product *= num
            has_odd = True

    return product if has_odd else 0  # Return 0 if there are no odd numbers

# Example usage:
numbers = [1, 2, 3, 4, 5]
result = product_of_odds(numbers)
print("The product of odd numbers in the list is:", result)
