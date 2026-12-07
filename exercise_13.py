#Write a Python program to find the largest number that is a multiple of 5 in a given list.

def get_largest_multiple_of_5(num_list):
    multiples_of_5 = [num for num in num_list if num % 5 == 0]
    if not multiples_of_5:
        return None  # Return None if no multiples of 5 are found
    return max(multiples_of_5)

# Example usage:
numbers = [10, 3, 15, 7, 20, 8]
largest_multiple = get_largest_multiple_of_5(numbers)
if largest_multiple is not None:
    print(f"The largest number that is a multiple of 5 in the list is: {largest_multiple}")
