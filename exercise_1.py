# 1. Sum Items in List
# Write a Python program to sum all the items in a list.

def sum_list(items):
    total = 0
    for x in items:
        total += x
    return total

number_list =[10, 20, 30, 40, 50] # define a list of numbers
result = sum_list(number_list) # call the function to sum the items in the list
print("The sum of the items in the list is:", result) # ouput the sum of the items in the list

    

