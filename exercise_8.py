# Write a Python program to multiply all elements in a list except those that are zero

def multiply_non_zero_elements(lst):
    product = 1
    for num in lst:
        if num != 0:
            product *= num
    return product

# Example usage:
numbers = [1, 2, 0, 4, 5]
result = multiply_non_zero_elements(numbers)
print("The product of non-zero elements in the list is:", result)

