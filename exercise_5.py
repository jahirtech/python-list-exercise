# Write a Python program to find the sum of the digits of each element in a list

def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        total_sum += sum(int(digit) for digit in str(abs(num)))
    return total_sum

# Example usage
numbers = [123, 456, 789]
result = sum_of_digits(numbers)
print("The sum of the digits of each element is:", result)
