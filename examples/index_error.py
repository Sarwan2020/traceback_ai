"""
Example demonstrating an IndexError

This script tries to access a list index that's out of range
to show how traceback.ai explains index errors.
"""

import traceback_ai

def get_third_item(items):
    """Get the third item from a list."""
    return items[2]  # Index 2 is the third item (0-based indexing)

def process_items(items):
    """Process a list of items."""
    first = items[0]
    third = get_third_item(items)
    return f"First: {first}, Third: {third}"

if __name__ == "__main__":
    # This list only has 2 items, but we try to access the 3rd
    my_items = ["apple", "banana"]
    result = process_items(my_items)
    print(result)
