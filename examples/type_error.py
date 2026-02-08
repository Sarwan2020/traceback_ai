"""
Example demonstrating a TypeError

This script demonstrates type mismatches
to show how traceback.ai explains type errors.
"""

import traceback_ai

def greet(name):
    """Greet someone by name."""
    return "Hello, " + name + "!"

def process_user(user_id):
    """Process a user by their ID."""
    greeting = greet(user_id)
    return greeting

if __name__ == "__main__":
    # This will cause a TypeError because we're passing an int instead of str
    result = process_user(42)
    print(result)
