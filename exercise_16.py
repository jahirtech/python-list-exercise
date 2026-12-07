# Write a Python program to get the smallest number from a list

def get_smallest_number(num_list):
    if not num_list:
        return None  # Return None if the list is empty
    return min(num_list)

# Example usage:
numbers = [3, 5, 1, 8, 2, 7, 4]
smallest_number = get_smallest_number(numbers)
if smallest_number is not None:
    print(f"The smallest number in the list is: {smallest_number}")
