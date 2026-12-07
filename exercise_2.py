# Write a Python program to find the sum of only the positive numbers in a given list.

def sum_of_positive_numbers(numbers):
    positive_sum = sum(num for num in numbers if num > 0)
    return positive_sum

# Example usage:
numbers = [-2, 3, -5, 8, 10, -1]
result = sum_of_positive_numbers(numbers)
print("The sum of positive numbers is:", result)    
