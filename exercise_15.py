
# Write a Python program to find the largest even number in a given list
def get_largest_even_number(num_list):
    even_numbers = [num for num in num_list if num % 2 == 0]
    if not even_numbers:
        return None  # Return None if no even numbers are found
    return max(even_numbers)

# Example usage:
numbers = [3, 5, 1, 8, 2, 7, 4]
largest_even = get_largest_even_number(numbers)
if largest_even is not None:
    print(f"The largest even number in the list is: {largest_even}")    
