"""
Example demonstrating an AttributeError

This script tries to access a non-existent attribute
to show how traceback.ai explains attribute errors.
"""

import traceback_ai

class Dog:
    """A simple Dog class."""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} says: Woof!"

def describe_dog(dog):
    """Describe a dog's characteristics."""
    print(f"Name: {dog.name}")
    print(f"Age: {dog.age}")
    print(f"Breed: {dog.breed}")  # This attribute doesn't exist!
    print(dog.bark())

if __name__ == "__main__":
    my_dog = Dog("Buddy", 5)
    describe_dog(my_dog)
