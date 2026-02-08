"""
Complex example with nested function calls and multiple operations

This demonstrates traceback.ai with a more realistic error scenario
involving data processing, API simulation, and business logic.
"""

import traceback_ai
import json

class DataProcessor:
    """Process and validate data from various sources."""
    
    def __init__(self, config):
        self.config = config
        self.cache = {}
    
    def fetch_user_data(self, user_id):
        """Simulate fetching user data from an API."""
        # Simulated API response
        users = {
            1: {"id": 1, "name": "Alice", "credits": 100},
            2: {"id": 2, "name": "Bob", "credits": 50},
            3: {"id": 3, "name": "Charlie", "credits": 0}
        }
        return users[user_id]
    
    def calculate_discount(self, user_data, purchase_amount):
        """Calculate discount based on user's credit score."""
        credits = user_data["credits"]
        
        # Intentional error: will cause ZeroDivisionError for Charlie
        discount_rate = purchase_amount / credits
        return min(discount_rate * 10, 50)  # Max 50% discount
    
    def process_purchase(self, user_id, item_name, amount):
        """Process a purchase transaction."""
        print(f"Processing purchase for user {user_id}...")
        
        user_data = self.fetch_user_data(user_id)
        discount = self.calculate_discount(user_data, amount)
        
        final_amount = amount - (amount * discount / 100)
        
        return {
            "user": user_data["name"],
            "item": item_name,
            "original_amount": amount,
            "discount": discount,
            "final_amount": final_amount
        }

def main():
    """Main application entry point."""
    config = {
        "api_url": "https://api.example.com",
        "timeout": 30,
        "retry_count": 3
    }
    
    processor = DataProcessor(config)
    
    # Process some purchases
    purchases = [
        (1, "Laptop", 1000),
        (2, "Mouse", 50),
        (3, "Keyboard", 150),  # This will fail - Charlie has 0 credits
    ]
    
    for user_id, item, amount in purchases:
        result = processor.process_purchase(user_id, item, amount)
        print(f"✓ Purchase completed: {result}")

if __name__ == "__main__":
    main()
