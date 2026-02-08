# traceback.ai - Quick Reference Card

## Installation

```bash
pip install traceback-ai
```

## Basic Usage

```python
import traceback_ai

# That's it! Errors now get AI explanations
result = 10 / 0
```

## Setup AI Backend

### Ollama (Local - Recommended)
```bash
ollama pull mistral && ollama serve
```

### OpenAI (Cloud)
```bash
export OPENAI_API_KEY="sk-your-key-here"
```

## Configuration

```bash
# Environment Variables
export TRACEBACK_AI_OLLAMA_MODEL="mistral"
export TRACEBACK_AI_OPENAI_MODEL="gpt-4o-mini"
export OPENAI_API_KEY="sk-..."
```

## Manual Control

```python
import traceback_ai

# Disable temporarily
traceback_ai.uninstall()

# Re-enable
traceback_ai.install()
```

## Development Commands

```bash
make install-dev   # Install with dev deps
make test          # Run tests
make test-cov      # Coverage report
make format        # Format with black
make lint          # Run flake8
make type-check    # Run mypy
make check-all     # All checks
make demo          # Interactive demo
make build         # Build package
```

## Project Structure

```
traceback_ai/
├── traceback_ai/          # Main package
│   ├── __init__.py        # Exception hook
│   ├── ai_explainer.py    # AI integration
│   └── scrubber.py        # Privacy scrubbing
├── tests/                 # Test suite
├── examples/              # 8 example scripts
├── demo.py               # Interactive demo
└── docs/                 # Documentation
```

## Key Files

- **README.md** - Main documentation
- **QUICKSTART.md** - 2-minute guide
- **SUMMARY.md** - Complete overview
- **IMPROVEMENTS.md** - Future roadmap
- **DEVELOPMENT.md** - Developer guide

## Run Examples

```bash
python demo.py                      # Interactive menu
python examples/simple_error.py     # ZeroDivisionError
python examples/type_error.py       # TypeError
python examples/complex_error.py    # Nested error
```

## Testing

```bash
pytest                              # All tests
pytest --cov=traceback_ai           # With coverage
pytest tests/test_scrubber.py -v    # Specific file
```

## Features

✅ Auto exception interception  
✅ AI explanations (2-3 sentences)  
✅ Ollama + OpenAI support  
✅ Privacy scrubbing  
✅ Zero dependencies  
✅ Python 3.8+  

## Privacy

- Local-first (Ollama)
- Auto-scrubs: paths, secrets, IPs
- No telemetry
- Open source

## Support

- 📖 Docs: See README.md
- 🐛 Issues: GitHub Issues
- 💬 Questions: GitHub Discussions
- 🤝 Contributing: See CONTRIBUTING.md

## Quick Test

```bash
# 1. Install
pip install -e .

# 2. Setup Ollama
ollama pull mistral && ollama serve

# 3. Test
python -c "import traceback_ai; x = 1/0"
```

## Publishing

```bash
python -m build
twine check dist/*
twine upload dist/*
```

## Links

- **Homepage**: https://github.com/yourusername/traceback-ai
- **PyPI**: https://pypi.org/project/traceback-ai/
- **Issues**: https://github.com/yourusername/traceback-ai/issues
- **License**: MIT

---

**Version**: 0.1.0 | **Python**: 3.8+ | **License**: MIT
