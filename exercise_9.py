# Write a Python program to find the product of numbers in a list without using a loop.
# We can use the `functools.reduce` function along with a lambda function to find the product of numbers in a list without using a loop. Here's a sample program:

import functools
def product_of_numbers(numbers):
    return functools.reduce(lambda x, y: x * y, numbers)


# Example usage:
numbers = [1, 2, 3, 4, 5]
result = product_of_numbers(numbers)
print("The product of numbers in the list is:", result)
