
# Write a Python program to multiply all the items in a list

def multiply_list_items(my_list):
    result = 1
    for item in my_list:
        result *= item
    return result
# Example usage
my_list = [1, 2, 3, 4, 5]
result = multiply_list_items(my_list)
print("The product of all items in the list is:", result)


