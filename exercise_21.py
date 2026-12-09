# Write a Python program to count strings where the first character appears more than once in the string.
def count_strings_with_repeated_first_char(strings):
    count = 0
    for string in strings:
        if len(string) > 0 and string.count(string[0]) > 1:
            count += 1
    return count
# Example usage
strings = ["apple", "banana", "cherry", "date", "elephant", "fig", "grape", "kiwi", "lemon", "mango"]
result = count_strings_with_repeated_first_char(strings)    
print("Number of strings where the first character appears more than once:", result)
