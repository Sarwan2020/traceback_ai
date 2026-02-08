"""
traceback.ai - AI-powered exception explanations for Python

Automatically intercepts unhandled exceptions and provides plain English
explanations using local or cloud-based AI models.

Usage:
    import traceback_ai  # That's it! Just import at the top of your script.

The library will automatically install a custom exception handler that:
1. Prints the original traceback
2. Sends it to an AI model (Ollama locally, or OpenAI as fallback)
3. Displays a plain English explanation of the error

Author: traceback.ai
License: MIT
"""

import sys
import traceback as tb_module
from typing import Optional

from .ai_explainer import get_ai_explanation
from .scrubber import scrub_traceback

__version__ = "0.1.0"
__all__ = ["install", "uninstall"]

# Store the original excepthook so we can restore it if needed
_original_excepthook = sys.excepthook
_is_installed = False


def custom_excepthook(exc_type, exc_value, exc_traceback):
    """
    Custom exception hook that provides AI-powered explanations.
    
    This function:
    1. Prints the original traceback using the default handler
    2. Scrubs sensitive information from the traceback
    3. Sends the traceback to an AI model for explanation
    4. Prints the AI-generated explanation
    
    Args:
        exc_type: The exception class
        exc_value: The exception instance
        exc_traceback: The traceback object
    """
    try:
        # First, print the original traceback using the default handler
        _original_excepthook(exc_type, exc_value, exc_traceback)
        
        # Generate a string representation of the traceback
        tb_lines = tb_module.format_exception(exc_type, exc_value, exc_traceback)
        full_traceback = "".join(tb_lines)
        
        # Scrub sensitive information
        scrubbed_traceback = scrub_traceback(full_traceback)
        
        # Get AI explanation
        print("\n" + "=" * 70)
        print(" AI Traceback Explanation:")
        print("=" * 70)
        
        explanation = get_ai_explanation(scrubbed_traceback)
        
        if explanation:
            print(explanation)
        else:
            print("Unable to generate AI explanation. Check your AI backend setup.")
            print("See README for instructions on setting up Ollama or OpenAI.")
        
        print("=" * 70)
        
    except Exception as e:
        # If anything goes wrong in our handler, we don't want to crash
        # Just print a simple error message and continue
        print(f"\n[traceback.ai] Error generating explanation: {e}", file=sys.stderr)


def install():
    """
    Manually install the custom exception hook.
    
    This is called automatically on import, but can be called manually
    if you want to reinstall after uninstalling.
    """
    global _is_installed
    
    if not _is_installed:
        sys.excepthook = custom_excepthook
        _is_installed = True


def uninstall():
    """
    Uninstall the custom exception hook and restore the original.
    
    Useful if you want to disable traceback.ai for certain parts of your code.
    """
    global _is_installed
    
    if _is_installed:
        sys.excepthook = _original_excepthook
        _is_installed = False


# Automatically install the hook when the module is imported
install()
