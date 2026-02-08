# Tests for traceback.ai

This directory contains unit tests for the traceback.ai library.

## Running Tests

```bash
# Install test dependencies
pip install -e ".[dev]"

# Run all tests
pytest

# Run with coverage
pytest --cov=traceback_ai --cov-report=html

# Run specific test file
pytest tests/test_scrubber.py -v

# Run specific test
pytest tests/test_scrubber.py::test_scrub_paths -v
```

## Test Structure

- `test_init.py` - Tests for the main module and exception hook installation
- `test_ai_explainer.py` - Tests for AI backend integration (Ollama, OpenAI)
- `test_scrubber.py` - Tests for sensitive data scrubbing

## Writing Tests

When adding new functionality, please include tests:

1. **Unit tests** for individual functions
2. **Integration tests** for component interaction
3. **Mock external APIs** to avoid real API calls in tests

Example:

```python
from unittest.mock import patch, MagicMock

@patch('traceback_ai.ai_explainer.urllib.request.urlopen')
def test_my_feature(mock_urlopen):
    # Mock the response
    mock_response = MagicMock()
    mock_response.read.return_value = b'{"result": "success"}'
    mock_urlopen.return_value.__enter__.return_value = mock_response
    
    # Test your feature
    result = my_function()
    assert result == "success"
```

## Coverage Goals

We aim for >80% code coverage. Check coverage with:

```bash
pytest --cov=traceback_ai --cov-report=term-missing
```

## CI/CD

Tests run automatically on:
- Pull requests
- Commits to main branch
- Release tags

Make sure all tests pass before submitting a PR!
