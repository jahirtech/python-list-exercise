#3. Get Largest Number in List
#Write a Python program to get the largest number from a list.

def get_largest_number(num_list):
    if not num_list:
        return None  # Return None if the list is empty
    largest_number = num_list[0]  # Assume the first number is the largest
    for num in num_list:
        if num > largest_number:
            largest_number = num  # Update largest_number if a larger number is found
    return largest_number

# Example usage:
numbers = [3, 5, 1, 8, 2]
largest = get_largest_number(numbers)
print("The largest number in the list is:", largest)
