"""
Example demonstrating an ImportError

This script tries to import a non-existent module
to show how traceback.ai explains import problems.
"""

import traceback_ai

# Try to import a module that doesn't exist
import this_module_does_not_exist

print("This line will never execute")
