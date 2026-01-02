#!/usr/bin/env python3
"""
Factorial Calculator
This module provides functions to calculate the factorial of a number.
"""


def factorial_iterative(n):
    """
    Calculate factorial using an iterative approach.

    Args:
        n (int): A non-negative integer

    Returns:
        int: The factorial of n

    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    """
    Calculate factorial using a recursive approach.

    Args:
        n (int): A non-negative integer

    Returns:
        int: The factorial of n

    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")

    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


def main():
    """
    Main function to demonstrate factorial calculations.
    """
    print("Factorial Calculator")
    print("=" * 50)

    # Test cases
    test_numbers = [0, 1, 5, 10, 15, 20]

    print("\nUsing Iterative Method:")
    print("-" * 50)
    for num in test_numbers:
        result = factorial_iterative(num)
        print(f"Factorial of {num:2d} = {result:,}")

    print("\nUsing Recursive Method:")
    print("-" * 50)
    for num in test_numbers:
        result = factorial_recursive(num)
        print(f"Factorial of {num:2d} = {result:,}")

    # Interactive mode
    print("\n" + "=" * 50)
    print("Interactive Mode (Enter 'q' to quit)")
    print("=" * 50)

    while True:
        user_input = input("\nEnter a non-negative integer: ").strip()

        if user_input.lower() == 'q':
            print("Exiting...")
            break

        try:
            n = int(user_input)
            result = factorial_iterative(n)
            print(f"Factorial of {n} = {result:,}")
        except ValueError as e:
            print(f"Error: {e}")
        except TypeError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
