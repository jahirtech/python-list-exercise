# Write a Python program to find the smallest missing positive integer from a list.
def find_smallest_missing_positive_integer(arr):
    # Create a set from the array for O(1) lookups
    num_set = set(arr)
    
    # Start checking from 1 upwards
    smallest_missing = 1
    
    while smallest_missing in num_set:
        smallest_missing += 1
        
    return smallest_missing
# Example usage:
numbers = [3, 4, -1, 1] 
smallest_missing_integer = find_smallest_missing_positive_integer(numbers)
print(f"The smallest missing positive integer is: {smallest_missing_integer}")
