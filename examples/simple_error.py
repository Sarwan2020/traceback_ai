"""
Simple example demonstrating a ZeroDivisionError

This script intentionally causes a division by zero error
to demonstrate how traceback.ai explains common errors.
"""

import traceback_ai

def divide(a, b):
    """Divide two numbers."""
    return a / b

def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    total = sum(numbers)
    count = len(numbers)
    return divide(total, count)

if __name__ == "__main__":
    # This will cause a ZeroDivisionError
    empty_list = []
    average = calculate_average(empty_list)
    print(f"Average: {average}")
