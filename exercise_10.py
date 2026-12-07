# Write a Python program to calculate the cumulative product of elements in a list.

def cumulative_product(numbers):
    cumulative = []
    product = 1
    for num in numbers:
        product *= num
        cumulative.append(product)
    return cumulative

# Example usage:
numbers = [1, 2, 3, 4, 5]
result = cumulative_product(numbers)
print("The cumulative product of elements in the list is:", result)
