"""
Tests for the main traceback_ai module
"""

import sys
import pytest
from traceback_ai import install, uninstall, custom_excepthook, _original_excepthook


def test_install():
    """Test that install() sets the custom excepthook."""
    # Save current hook
    current_hook = sys.excepthook
    
    # Install
    install()
    
    # Should be our custom hook
    assert sys.excepthook == custom_excepthook
    
    # Restore
    sys.excepthook = current_hook


def test_uninstall():
    """Test that uninstall() restores the original excepthook."""
    # Install first
    install()
    assert sys.excepthook == custom_excepthook
    
    # Uninstall
    uninstall()
    
    # Should be back to original
    assert sys.excepthook == _original_excepthook


def test_install_idempotent():
    """Test that calling install() multiple times is safe."""
    original = sys.excepthook
    
    install()
    hook1 = sys.excepthook
    
    install()
    hook2 = sys.excepthook
    
    # Should be the same custom hook
    assert hook1 == hook2 == custom_excepthook
    
    # Restore
    sys.excepthook = original


def test_uninstall_idempotent():
    """Test that calling uninstall() multiple times is safe."""
    install()
    
    uninstall()
    hook1 = sys.excepthook
    
    uninstall()
    hook2 = sys.excepthook
    
    # Should still be the original
    assert hook1 == hook2 == _original_excepthook


def test_custom_excepthook_handles_errors():
    """Test that the custom excepthook doesn't crash on errors."""
    # This is a basic test that the hook can be called
    # In a real scenario, we'd mock the AI explainer to avoid actual API calls
    
    try:
        # Create a test exception
        raise ValueError("Test error")
    except Exception as e:
        exc_type = type(e)
        exc_value = e
        exc_traceback = e.__traceback__
        
        # This should not raise an exception itself
        # (even if AI backends are unavailable)
        try:
            custom_excepthook(exc_type, exc_value, exc_traceback)
        except Exception as hook_error:
            pytest.fail(f"Exception hook raised an error: {hook_error}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
