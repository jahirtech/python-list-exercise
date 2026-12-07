# Write a Python program to find the largest unique number in a list where duplicates exist
def largest_unique_number(numbers):
    # Create a dictionary to count occurrences of each number
    count_dict = {}
    for num in numbers:
        if num in count_dict:
            count_dict[num] += 1
        else:
            count_dict[num] = 1

    # Filter out numbers that occur more than once
    unique_numbers = [num for num, count in count_dict.items() if count == 1]

    # Return the largest unique number or None if there are no unique numbers
    return max(unique_numbers) if unique_numbers else None
  
# Example usage:
numbers = [3, 5, 1, 8, 2, 5, 3]
largest_unique = largest_unique_number(numbers) 
print("The largest unique number in the list is:", largest_unique)
