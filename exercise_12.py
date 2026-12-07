# Write a Python program to find the second largest number in a list.

def get_second_largest_number(num_list):
    if len(num_list) < 2:
        return None  # Return None if there are fewer than 2 numbers in the list
    unique_numbers = list(set(num_list))  # Remove duplicates
    unique_numbers.sort(reverse=True)  # Sort the list in descending order
    return unique_numbers[1]  # Return the second largest number

# Example usage:
numbers = [3, 5, 1, 8, 2, 8]
second_largest = get_second_largest_number(numbers) 
if second_largest is not None:
    print(f"The second largest number in the list is: {second_largest}")    