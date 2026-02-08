"""
Tests for the ai_explainer module
"""

import pytest
from unittest.mock import patch, MagicMock
from traceback_ai.ai_explainer import (
    create_prompt,
    try_ollama,
    try_openai,
    get_ai_explanation,
    get_setup_instructions
)


def test_create_prompt():
    """Test prompt creation."""
    traceback = "ZeroDivisionError: division by zero"
    prompt = create_prompt(traceback)
    
    assert "ZeroDivisionError" in prompt
    assert "division by zero" in prompt
    assert "plain English" in prompt.lower() or "concise" in prompt.lower()


def test_get_setup_instructions():
    """Test setup instructions generation."""
    instructions = get_setup_instructions()
    
    assert "Ollama" in instructions
    assert "OpenAI" in instructions
    assert "ollama pull" in instructions
    assert "OPENAI_API_KEY" in instructions


@patch('traceback_ai.ai_explainer.urllib.request.urlopen')
def test_try_ollama_success(mock_urlopen):
    """Test successful Ollama request."""
    # Mock successful response
    mock_response = MagicMock()
    mock_response.read.return_value = b'{"response": "This is a test explanation"}'
    mock_response.__enter__.return_value = mock_response
    mock_urlopen.return_value = mock_response
    
    result = try_ollama("test traceback")
    
    assert result == "This is a test explanation"


@patch('traceback_ai.ai_explainer.urllib.request.urlopen')
def test_try_ollama_failure(mock_urlopen):
    """Test Ollama request failure."""
    # Mock connection error
    mock_urlopen.side_effect = Exception("Connection refused")
    
    result = try_ollama("test traceback")
    
    assert result is None


@patch('traceback_ai.ai_explainer.OPENAI_API_KEY', 'test-key')
@patch('traceback_ai.ai_explainer.urllib.request.urlopen')
def test_try_openai_success(mock_urlopen):
    """Test successful OpenAI request."""
    # Mock successful response
    mock_response = MagicMock()
    mock_response.read.return_value = b'''
    {
        "choices": [
            {"message": {"content": "This is an OpenAI explanation"}}
        ]
    }
    '''
    mock_response.__enter__.return_value = mock_response
    mock_urlopen.return_value = mock_response
    
    result = try_openai("test traceback")
    
    assert result == "This is an OpenAI explanation"


@patch('traceback_ai.ai_explainer.OPENAI_API_KEY', None)
def test_try_openai_no_key():
    """Test OpenAI without API key."""
    result = try_openai("test traceback")
    assert result is None


@patch('traceback_ai.ai_explainer.try_ollama')
@patch('traceback_ai.ai_explainer.try_openai')
def test_get_ai_explanation_ollama_first(mock_openai, mock_ollama):
    """Test that Ollama is tried first."""
    mock_ollama.return_value = "Ollama explanation"
    mock_openai.return_value = "OpenAI explanation"
    
    result = get_ai_explanation("test traceback")
    
    # Should use Ollama and not call OpenAI
    mock_ollama.assert_called_once()
    mock_openai.assert_not_called()
    assert "Ollama" in result
    assert "Ollama explanation" in result


@patch('traceback_ai.ai_explainer.try_ollama')
@patch('traceback_ai.ai_explainer.try_openai')
def test_get_ai_explanation_fallback_to_openai(mock_openai, mock_ollama):
    """Test fallback to OpenAI when Ollama fails."""
    mock_ollama.return_value = None
    mock_openai.return_value = "OpenAI explanation"
    
    result = get_ai_explanation("test traceback")
    
    # Should try both
    mock_ollama.assert_called_once()
    mock_openai.assert_called_once()
    assert "OpenAI" in result
    assert "OpenAI explanation" in result


@patch('traceback_ai.ai_explainer.try_ollama')
@patch('traceback_ai.ai_explainer.try_openai')
def test_get_ai_explanation_no_backend(mock_openai, mock_ollama):
    """Test when no backend is available."""
    mock_ollama.return_value = None
    mock_openai.return_value = None
    
    result = get_ai_explanation("test traceback")
    
    # Should return setup instructions
    assert "Ollama" in result
    assert "OpenAI" in result
    assert "install" in result.lower() or "setup" in result.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
