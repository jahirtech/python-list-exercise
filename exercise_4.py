# Write a Python program to find the sum of numbers in a nested list

def sum_nested_list(nested_list):
    total_sum = 0
    for element in nested_list:
        if isinstance(element, list):
            total_sum += sum_nested_list(element)  # Recursively sum nested lists
        else:
            total_sum += element  # Add the number to the total sum
    return total_sum

# Example usage
nested_list = [1, 2, [3, 4], [5, [6, 7]], 8]
result = sum_nested_list(nested_list)  # Call the function to sum the items in the nested list
print("The sum of the items in the nested list is:", result)  # Output the

