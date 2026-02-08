# traceback.ai - Project Overview

## What is traceback.ai?

traceback.ai is a Python library that automatically intercepts unhandled exceptions and provides plain English explanations using AI. It helps developers understand cryptic error messages faster by translating technical stack traces into actionable insights.

## Key Features

✨ **Zero Configuration** - Just `import traceback_ai`  
🏠 **Privacy First** - Uses local Ollama by default  
☁️ **Smart Fallback** - OpenAI as backup  
🔒 **Auto-Scrubbing** - Removes sensitive data  
⚡ **Synchronous** - Works with CLI scripts  

## Quick Start

```bash
pip install traceback-ai
```

```python
import traceback_ai

result = 10 / 0  # Get AI explanation automatically!
```

## Documentation

- **[README.md](README.md)** - Main documentation and usage guide
- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 2 minutes
- **[DEVELOPMENT.md](DEVELOPMENT.md)** - Developer guide
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to contribute
- **[IMPROVEMENTS.md](IMPROVEMENTS.md)** - Future roadmap
- **[CHANGELOG.md](CHANGELOG.md)** - Version history

## Project Structure

```
traceback-ai/
│
├── traceback_ai/              # 📦 Main Package
│   ├── __init__.py           # Exception hook installation
│   ├── ai_explainer.py       # AI backend integration (Ollama, OpenAI)
│   └── scrubber.py           # Privacy & data scrubbing
│
├── tests/                     # 🧪 Test Suite
│   ├── test_init.py          # Hook installation tests
│   ├── test_ai_explainer.py  # AI backend tests
│   └── test_scrubber.py      # Scrubbing tests
│
├── examples/                  # 📚 Example Scripts
│   ├── simple_error.py       # ZeroDivisionError
│   ├── type_error.py         # TypeError
│   ├── attribute_error.py    # AttributeError
│   ├── key_error.py          # KeyError
│   ├── index_error.py        # IndexError
│   ├── complex_error.py      # Nested error scenario
│   └── manual_control.py     # install()/uninstall() demo
│
├── .github/                   # ⚙️ CI/CD
│   └── workflows/
│       └── ci.yml            # GitHub Actions workflow
│
├── docs/                      # 📖 Documentation
│   ├── QUICKSTART.md         # Quick start guide
│   ├── DEVELOPMENT.md        # Developer guide
│   ├── CONTRIBUTING.md       # Contribution guide
│   ├── IMPROVEMENTS.md       # Future roadmap
│   └── CHANGELOG.md          # Version history
│
├── setup.py                   # 📦 Package setup (legacy)
├── pyproject.toml            # 📦 Modern package config
├── MANIFEST.in               # 📦 Package manifest
├── requirements-dev.txt      # 🛠️ Dev dependencies
├── Makefile                  # 🛠️ Development commands
├── demo.py                   # 🎬 Interactive demo
├── .gitignore                # 🚫 Git ignore rules
├── LICENSE                   # ⚖️ MIT License
└── README.md                 # 📄 Main documentation
```

## Architecture

### Core Components

1. **Exception Hook (`__init__.py`)**
   - Installs custom `sys.excepthook`
   - Catches unhandled exceptions
   - Coordinates scrubbing and AI explanation

2. **AI Explainer (`ai_explainer.py`)**
   - Backend abstraction layer
   - Ollama integration (local)
   - OpenAI integration (cloud)
   - Fallback chain logic
   - Prompt engineering

3. **Scrubber (`scrubber.py`)**
   - Path sanitization
   - Credential masking
   - IP address removal
   - Environment variable scrubbing

### Data Flow

```
Exception Occurs
    ↓
sys.excepthook triggered
    ↓
Print original traceback
    ↓
Scrub sensitive data
    ↓
Try Ollama (local)
    ↓ (if fails)
Try OpenAI (cloud)
    ↓ (if fails)
Show setup instructions
    ↓
Display AI explanation
```

## Technology Stack

- **Language**: Python 3.8+
- **Dependencies**: None (stdlib only!)
- **AI Backends**: Ollama, OpenAI
- **Testing**: pytest, pytest-cov
- **Formatting**: black
- **Linting**: flake8
- **Type Checking**: mypy
- **CI/CD**: GitHub Actions
- **License**: MIT

## Development Commands

```bash
make install-dev   # Install with dev dependencies
make test          # Run tests
make test-cov      # Run tests with coverage
make format        # Format code with black
make lint          # Run flake8
make type-check    # Run mypy
make check-all     # Run all checks
make build         # Build package
make demo          # Run interactive demo
```

## Testing

The project has comprehensive test coverage:

- **Unit tests** for all modules
- **Mock tests** for external API calls
- **Integration tests** for end-to-end flows
- **CI/CD** runs tests on multiple OS and Python versions

Run tests:
```bash
pytest
pytest --cov=traceback_ai
```

## Configuration

Currently via environment variables:

```bash
# Ollama settings
export TRACEBACK_AI_OLLAMA_MODEL="mistral"

# OpenAI settings  
export TRACEBACK_AI_OPENAI_MODEL="gpt-4o-mini"
export OPENAI_API_KEY="sk-your-key-here"
```

**Future**: Configuration file support (`.tracebackai.yml`)

## Privacy & Security

- **Local-first**: Defaults to Ollama (runs on your machine)
- **Automatic scrubbing**: Removes sensitive information
- **No telemetry**: No usage data collection
- **Open source**: Audit the code yourself

## Extensibility

The design allows for:

- ✅ Adding new AI backends
- ✅ Custom scrubbing rules
- ✅ Configuration options
- ✅ Plugin system (future)

## Performance

- **No overhead** during normal execution
- **Blocking** only when exception occurs
- **Timeout**: 30 seconds for AI requests
- **Graceful degradation** if AI unavailable

## Use Cases

### ✅ Great For

- CLI scripts and tools
- Development and debugging
- Learning and education
- Prototyping and experiments
- Local development

### ⚠️ Not Recommended For

- Production web servers (use proper error tracking)
- High-frequency errors (can be slow)
- Systems requiring 100% uptime
- Applications with extremely sensitive data

## Roadmap

### v0.2.0 (Next)
- Configuration file support
- Additional AI backends (Claude, Gemini)
- Enhanced scrubbing

### v0.3.0
- Async mode
- Logging framework integration
- Smart caching

### v0.4.0
- Web UI dashboard
- VSCode extension

### v1.0.0
- Production-ready
- Plugin system
- Multi-language support

See [IMPROVEMENTS.md](IMPROVEMENTS.md) for full roadmap.

## Community

- **GitHub**: [yourusername/traceback-ai](https://github.com/yourusername/traceback-ai)
- **Issues**: Report bugs and request features
- **Discussions**: Ask questions and share ideas
- **Contributing**: See [CONTRIBUTING.md](CONTRIBUTING.md)

## License

MIT License - see [LICENSE](LICENSE) for details.

## Credits

Built with ❤️ by developers tired of cryptic error messages.

**Powered by:**
- [Ollama](https://ollama.ai/) - Local LLM runtime
- [OpenAI](https://openai.com/) - Cloud AI models
- Python standard library

## Support

If you find this project helpful:

- ⭐ Star the repository
- 🐛 Report bugs
- 💡 Suggest features
- 🤝 Contribute code
- 📢 Share with others

---

**Version:** 0.1.0  
**Last Updated:** February 2026  
**Status:** Alpha - actively developed
