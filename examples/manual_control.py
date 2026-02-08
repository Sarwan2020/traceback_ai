"""
Example showing how to manually control traceback.ai

Demonstrates install() and uninstall() methods for fine-grained control.
"""

import traceback_ai

print("traceback.ai is active by default\n")

# This error will get AI explanation
try:
    print("Test 1: With AI explanation enabled")
    x = 1 / 0
except:
    pass  # Caught, so no AI explanation

# Cause an unhandled exception (will get AI explanation)
def test_with_ai():
    return "hello" + 123

print("\nTest 2: Unhandled exception with AI explanation")
# Uncomment to test:
# test_with_ai()

# Disable AI explanations
print("\nDisabling AI explanations...")
traceback_ai.uninstall()

print("Test 3: With AI explanation disabled")
# This would show standard traceback only
# Uncomment to test:
# result = [1, 2, 3][10]

# Re-enable AI explanations
print("\nRe-enabling AI explanations...")
traceback_ai.install()

print("Test 4: With AI explanation re-enabled")
# Uncomment to test:
# missing_variable = some_undefined_variable

print("\nAll tests completed (uncomment lines to test errors)")
