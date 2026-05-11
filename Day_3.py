#Check even or odd
def even_odd(number: int) -> str:
    """
    Determines whether a number is even or odd.

    Args:
        number (int): The input integer.

    Returns:
        str: 'Even' if number is even, otherwise 'Odd'.
    """
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

#Grade calculator
def calculate_grade(marks: int) -> str:
    """
    Returns grade based on marks using conditional branching.

    Args:
        marks (int): Student marks (0-100).

    Returns:
        str: Grade A, B, C, D, or F.
    """
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"
    

#Sum until threshold
def sum_until_limit(numbers: list, limit: int) -> int:
    """
    Sums numbers until the running total exceeds a limit.

    Args:
        numbers (list): List of integers.
        limit (int): Threshold limit.

    Returns:
        int: Sum stopped at or before exceeding limit.
    """
    total = 0
    i = 0

    while i < len(numbers):
        total += numbers[i]
        if total > limit:
            break
        i += 1

    return total

#filter positive num
def get_positive_numbers(numbers: list) -> list:
    """
    Filters out negative numbers using continue statement.

    Args:
        numbers (list): List of integers.

    Returns:
        list: Only positive numbers.
    """
    result = []

    for num in numbers:
        if num < 0:
            continue
        result.append(num)

    return result

#Finding first prime numbers

def find_first_prime(numbers: list) -> int:
    """
    Finds the first prime number in a list.

    Args:
        numbers (list): List of integers.

    Returns:
        int: First prime number, or -1 if none found.
    """
    for num in numbers:
        if num < 2:
            continue

        is_prime = True

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            return num

    return -1

print(even_odd(11))
print(even_odd(24))

print(calculate_grade(85))
print(calculate_grade(39))

print(sum_until_limit([5, 10, 15, 20, 25], 40))
print(sum_until_limit([2, 4, 6, 8, 10], 15))

print(get_positive_numbers([3, -1, 0, 7, -5, 9]))

print(find_first_prime([4, 6, 8, 9, 11, 15]))
print(find_first_prime([1, 4, 6, 8]))