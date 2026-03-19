
import random

def generate_random_numbers(count=10, max_value=100, prohibited=None):
    """
    Generate and print `count` random numbers from 1 to `max_value`,
    excluding any numbers in the `prohibited` list. After generating,
    sort the numbers from least to greatest and print them.
    """
    if prohibited is None:
        prohibited = [1, 4, 7, 9, 12,23,24,25,26,27,28,29,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,105,167,56,136]

    numbers = []
    for _ in range(count):
        num = random.randint(1, max_value)
        while num in prohibited:
            num = random.randint(1, max_value)
        numbers.append(num)

    # Sort from least to greatest
    numbers.sort()

    # Print each number (sorted)
    for n in numbers:
        print(n)

# Example usage:
generate_random_numbers(5, 302)
