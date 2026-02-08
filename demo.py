"""
Demo script to showcase traceback.ai capabilities

This script demonstrates various error scenarios and how traceback.ai
provides helpful AI-powered explanations.

Usage:
    python demo.py [error_number]
    
    If no error number is provided, it will show the menu.
"""

import sys
import traceback_ai

def demo_menu():
    """Display available demo errors."""
    print("\n" + "="*70)
    print("🤖 traceback.ai Demo - AI-Powered Error Explanations")
    print("="*70)
    print("\nAvailable error demonstrations:\n")
    print("  1. ZeroDivisionError    - Division by zero")
    print("  2. TypeError            - String concatenation with int")
    print("  3. AttributeError       - Non-existent object attribute")
    print("  4. KeyError             - Missing dictionary key")
    print("  5. IndexError           - List index out of bounds")
    print("  6. NameError            - Undefined variable")
    print("  7. FileNotFoundError    - Opening non-existent file")
    print("  8. ValueError           - Invalid value conversion")
    print("\n  0. Exit\n")
    print("="*70)


def error_1_zero_division():
    """ZeroDivisionError demonstration."""
    print("\n📊 Calculating average of empty list...\n")
    numbers = []
    total = sum(numbers)
    count = len(numbers)
    average = total / count  # ZeroDivisionError!
    print(f"Average: {average}")


def error_2_type_error():
    """TypeError demonstration."""
    print("\n👋 Greeting a user...\n")
    user_id = 12345
    greeting = "Hello, user #" + user_id  # TypeError!
    print(greeting)


def error_3_attribute_error():
    """AttributeError demonstration."""
    print("\n🐕 Describing a dog...\n")
    
    class Dog:
        def __init__(self, name):
            self.name = name
    
    my_dog = Dog("Buddy")
    print(f"Dog's name: {my_dog.name}")
    print(f"Dog's breed: {my_dog.breed}")  # AttributeError!


def error_4_key_error():
    """KeyError demonstration."""
    print("\n📧 Looking up user email...\n")
    user_data = {
        "name": "Alice",
        "age": 30,
        "username": "alice123"
    }
    email = user_data["email"]  # KeyError!
    print(f"Email: {email}")


def error_5_index_error():
    """IndexError demonstration."""
    print("\n📝 Accessing list items...\n")
    items = ["apple", "banana"]
    print(f"First item: {items[0]}")
    print(f"Second item: {items[1]}")
    print(f"Third item: {items[2]}")  # IndexError!


def error_6_name_error():
    """NameError demonstration."""
    print("\n🔍 Using an undefined variable...\n")
    message = "Starting calculation..."
    print(message)
    result = calculate_something()  # NameError!
    print(f"Result: {result}")


def error_7_file_not_found():
    """FileNotFoundError demonstration."""
    print("\n📂 Reading configuration file...\n")
    with open("config_that_does_not_exist.ini", "r") as f:  # FileNotFoundError!
        config = f.read()
    print(config)


def error_8_value_error():
    """ValueError demonstration."""
    print("\n🔢 Converting string to number...\n")
    user_input = "not a number"
    number = int(user_input)  # ValueError!
    print(f"Number: {number}")


def run_demo(choice):
    """Run the selected demo."""
    demos = {
        1: ("ZeroDivisionError", error_1_zero_division),
        2: ("TypeError", error_2_type_error),
        3: ("AttributeError", error_3_attribute_error),
        4: ("KeyError", error_4_key_error),
        5: ("IndexError", error_5_index_error),
        6: ("NameError", error_6_name_error),
        7: ("FileNotFoundError", error_7_file_not_found),
        8: ("ValueError", error_8_value_error),
    }
    
    if choice not in demos:
        print(f"\n❌ Invalid choice: {choice}")
        return
    
    error_name, error_func = demos[choice]
    print(f"\n🎬 Demonstrating: {error_name}")
    print("-" * 70)
    
    try:
        error_func()
    except Exception:
        # The exception will be handled by traceback.ai's custom excepthook
        # Re-raise to trigger it
        raise


def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        # Run specific demo from command line
        try:
            choice = int(sys.argv[1])
            if choice == 0:
                print("\n👋 Goodbye!")
                return
            run_demo(choice)
        except ValueError:
            print(f"\n❌ Invalid argument: {sys.argv[1]}")
            print("Usage: python demo.py [1-8]")
    else:
        # Interactive mode
        demo_menu()
        try:
            choice = int(input("Select a demo (0-8): "))
            if choice == 0:
                print("\n👋 Goodbye!")
                return
            run_demo(choice)
        except (ValueError, KeyboardInterrupt):
            print("\n\n👋 Goodbye!")


if __name__ == "__main__":
    print("\n🤖 traceback.ai is active!")
    print("💡 Make sure Ollama is running (ollama serve) or set OPENAI_API_KEY")
    main()
