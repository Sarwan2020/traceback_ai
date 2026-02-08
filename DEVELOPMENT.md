# Development Guide

Guide for developers working on traceback.ai.

## Setup Development Environment

### 1. Clone and Install

```bash
# Clone the repository
git clone https://github.com/yourusername/traceback-ai.git
cd traceback-ai

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"
```

### 2. Install AI Backend for Testing

```bash
# Option 1: Ollama (recommended for development)
# Install from https://ollama.ai
ollama pull mistral
ollama serve

# Option 2: OpenAI (requires API key)
export OPENAI_API_KEY="sk-your-key-here"
```

## Project Structure

```
traceback-ai/
├── traceback_ai/           # Main package
│   ├── __init__.py         # Exception hook and main interface
│   ├── ai_explainer.py     # AI backend integration
│   └── scrubber.py         # Privacy/scrubbing utilities
├── tests/                  # Test suite
│   ├── test_init.py
│   ├── test_ai_explainer.py
│   └── test_scrubber.py
├── examples/               # Example error scripts
├── docs/                   # Documentation
├── .github/                # GitHub Actions CI/CD
├── setup.py               # Package setup (legacy)
├── pyproject.toml         # Modern package configuration
└── README.md              # Main documentation
```

## Development Workflow

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=traceback_ai --cov-report=html

# Run specific test file
pytest tests/test_scrubber.py -v

# Run specific test
pytest tests/test_scrubber.py::test_scrub_paths -v

# Watch mode (requires pytest-watch)
pip install pytest-watch
ptw
```

### Code Quality

```bash
# Format code with black
black traceback_ai/

# Check formatting
black --check traceback_ai/

# Lint with flake8
flake8 traceback_ai/

# Type checking with mypy
mypy traceback_ai/ --ignore-missing-imports

# Run all checks
black --check traceback_ai/ && flake8 traceback_ai/ && mypy traceback_ai/
```

### Testing Changes

```bash
# Test your changes with the demo
python demo.py 1

# Test with example scripts
python examples/simple_error.py

# Test in a separate script
python -c "import traceback_ai; result = 1/0"
```

## Making Changes

### Adding a New AI Backend

1. Edit `traceback_ai/ai_explainer.py`
2. Add a new `try_backend()` function:

```python
def try_anthropic(traceback: str) -> Optional[str]:
    """Try to get explanation from Anthropic Claude."""
    # Implementation here
    pass
```

3. Update `get_ai_explanation()` to include new backend:

```python
def get_ai_explanation(traceback: str) -> str:
    # Try Ollama first
    explanation = try_ollama(traceback)
    if explanation:
        return explanation
    
    # Try new backend
    explanation = try_anthropic(traceback)
    if explanation:
        return explanation
    
    # Fall back to OpenAI
    # ...
```

4. Add tests in `tests/test_ai_explainer.py`
5. Update documentation

### Adding New Scrubbing Rules

1. Edit `traceback_ai/scrubber.py`
2. Add a new scrubbing function:

```python
def scrub_custom_pattern(traceback: str) -> str:
    """Scrub custom sensitive pattern."""
    pattern = re.compile(r'SENSITIVE_PATTERN')
    return pattern.sub('[REDACTED]', traceback)
```

3. Update `scrub_traceback()` to call it:

```python
def scrub_traceback(traceback: str) -> str:
    result = traceback
    result = scrub_paths(result)
    result = scrub_environment_variables(result)
    result = scrub_custom_pattern(result)  # Add here
    # ...
    return result
```

4. Add tests in `tests/test_scrubber.py`

### Adding Configuration Options

Currently, configuration is via environment variables. To add a new option:

1. Define the variable in `ai_explainer.py` or `__init__.py`:

```python
MY_NEW_OPTION = os.environ.get("TRACEBACK_AI_MY_OPTION", "default_value")
```

2. Document it in README.md under "Configuration"
3. Update examples if needed

## Testing Locally

### Install Local Package

```bash
# Uninstall any existing installation
pip uninstall traceback-ai -y

# Install from local directory
pip install -e .

# Or with dev dependencies
pip install -e ".[dev]"
```

### Test in Another Project

```bash
# In another directory
cd /path/to/test/project

# Create a test file
cat > test.py << 'EOF'
import traceback_ai
result = 10 / 0
EOF

# Run it
python test.py
```

## Building and Packaging

### Build Package

```bash
# Install build tools
pip install build twine

# Build distribution packages
python -m build

# This creates:
# - dist/traceback_ai-0.1.0-py3-none-any.whl
# - dist/traceback-ai-0.1.0.tar.gz
```

### Check Package

```bash
# Verify package metadata
twine check dist/*

# Test installation from wheel
pip install dist/traceback_ai-0.1.0-py3-none-any.whl
```

### Upload to PyPI

```bash
# Test on TestPyPI first
twine upload --repository testpypi dist/*

# Then upload to real PyPI
twine upload dist/*
```

## Debugging Tips

### Debug the Exception Hook

```python
import sys
import traceback_ai

# Print when hook is called
original_hook = traceback_ai.custom_excepthook

def debug_hook(exc_type, exc_value, exc_traceback):
    print("DEBUG: Exception hook called!")
    print(f"Type: {exc_type}")
    print(f"Value: {exc_value}")
    original_hook(exc_type, exc_value, exc_traceback)

sys.excepthook = debug_hook

# Trigger error
1 / 0
```

### Debug AI Responses

Add print statements in `ai_explainer.py`:

```python
def try_ollama(traceback: str) -> Optional[str]:
    try:
        prompt = create_prompt(traceback)
        print(f"DEBUG: Prompt length: {len(prompt)}")
        # ... rest of function
        print(f"DEBUG: Response: {result}")
```

### Debug Scrubbing

```python
from traceback_ai.scrubber import scrub_traceback

test_tb = """File "/Users/alice/secret/project/main.py", line 10
AWS_KEY='AKIAI1234567890'
Connection to 192.168.1.100 failed"""

result = scrub_traceback(test_tb)
print("ORIGINAL:", test_tb)
print("SCRUBBED:", result)
```

## CI/CD

The project uses GitHub Actions for CI/CD:

- `.github/workflows/ci.yml` - Runs tests on push/PR
- Tests run on: Ubuntu, macOS, Windows
- Python versions: 3.8, 3.9, 3.10, 3.11, 3.12

## Release Process

1. Update version in:
   - `traceback_ai/__init__.py` (`__version__`)
   - `setup.py` (`version`)
   - `pyproject.toml` (`version`)

2. Update `CHANGELOG.md` with release notes

3. Commit changes:
   ```bash
   git add .
   git commit -m "Release v0.2.0"
   git tag v0.2.0
   git push origin main --tags
   ```

4. Build and upload to PyPI:
   ```bash
   python -m build
   twine upload dist/*
   ```

5. Create GitHub release from tag

## Getting Help

- 💬 **Discussions**: Ask questions in GitHub Discussions
- 🐛 **Issues**: Report bugs or request features
- 📧 **Email**: For private inquiries

## Code Review Checklist

Before submitting a PR, ensure:

- [ ] Tests pass (`pytest`)
- [ ] Code is formatted (`black`)
- [ ] No linting errors (`flake8`)
- [ ] Type hints are correct (`mypy`)
- [ ] Documentation is updated
- [ ] CHANGELOG.md is updated
- [ ] Examples work correctly
- [ ] No sensitive data in commits

---

Happy coding! 🚀
