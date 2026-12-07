# Write a Python program to find the smallest number that is a prime number in a given list

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def find_smallest_prime(num_list):
    primes = [num for num in num_list if is_prime(num)]
    return min(primes) if primes else None

# Example usage:
numbers = [4, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
smallest_prime = find_smallest_prime(numbers)
if smallest_prime is not None:
    print(f"The smallest prime number in the list is: {smallest_prime}")
