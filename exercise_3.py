# Write a Python program to sum all numbers in a list 
# except those that are multiples of 3

def sum_excluding_multiples_of_three(numbers):
    # use a generator expression to sum only the numbers that are not multiples of 3
    total_sum = sum(num for num in numbers if num % 3 != 0) 
    return total_sum

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = sum_excluding_multiples_of_three(numbers)
print("The sum of numbers excluding multiples of 3 is:", result)