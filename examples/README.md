# Examples Directory

This directory contains example scripts demonstrating various error types and how traceback.ai explains them.

## Running Examples

Each example is designed to fail intentionally to demonstrate traceback.ai's explanations:

```bash
# Make sure you have traceback.ai installed
cd examples

# Basic errors
python simple_error.py      # ZeroDivisionError
python type_error.py        # TypeError
python import_error.py      # ImportError (ModuleNotFoundError)
python attribute_error.py   # AttributeError
python key_error.py         # KeyError
python index_error.py       # IndexError

# Advanced examples
python complex_error.py     # Nested error in realistic scenario
python manual_control.py    # Demonstrates install/uninstall
```

## Before Running

Make sure you have either:

1. **Ollama installed and running** (recommended):
   ```bash
   ollama pull mistral
   ollama serve
   ```

2. **OpenAI API key set** (fallback):
   ```bash
   export OPENAI_API_KEY="sk-your-key-here"
   ```

## Example Descriptions

- **simple_error.py** - Division by zero in a simple calculation
- **type_error.py** - String concatenation with wrong type
- **import_error.py** - Importing a non-existent module
- **attribute_error.py** - Accessing a non-existent attribute
- **key_error.py** - Accessing a missing dictionary key
- **index_error.py** - List index out of range
- **complex_error.py** - Realistic nested error in a data processing scenario
- **manual_control.py** - Shows how to manually enable/disable traceback.ai

## Expected Output

Each example will show:

1. The standard Python traceback (unchanged)
2. A separator line
3. An AI-generated explanation of the error
4. The source of the explanation (Ollama or OpenAI)

Example output:

```
Traceback (most recent call last):
  File "simple_error.py", line 21, in <module>
    average = calculate_average(empty_list)
  File "simple_error.py", line 16, in calculate_average
    return divide(total, count)
  File "simple_error.py", line 9, in divide
    return a / b
ZeroDivisionError: division by zero

======================================================================
🤖 AI Explanation:
======================================================================
[via Ollama/mistral]
The error occurs because you're attempting to divide by zero, which happens
when calculating the average of an empty list (length = 0). Add a check before
division: `if count > 0:` or handle empty lists separately to avoid this error.
======================================================================
```
