# Write a Python program to find the smallest number that is a multiple of 3 in a given list
def find_smallest_multiple_of_3(numbers):
    multiples_of_3 = [n for n in numbers if n % 3 == 0]
    return min(multiples_of_3) if multiples_of_3 else None

# Example usage:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = find_smallest_multiple_of_3(numbers)
print(result)