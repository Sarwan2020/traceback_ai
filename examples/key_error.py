"""
Example demonstrating a KeyError

This script tries to access a dictionary key that doesn't exist
to show how traceback.ai explains key errors.
"""

import traceback_ai

def get_user_email(user_data):
    """Get a user's email from their data dictionary."""
    return user_data["email"]

def send_welcome_email(user_data):
    """Send a welcome email to a user."""
    email = get_user_email(user_data)
    print(f"Sending welcome email to {email}")

if __name__ == "__main__":
    # This user data is missing the 'email' key
    user = {
        "name": "Alice",
        "age": 30,
        "username": "alice123"
    }
    
    send_welcome_email(user)
