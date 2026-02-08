# traceback.ai 🤖

**AI-powered Python exception explanations that actually make sense.**

Stop squinting at cryptic stack traces. Import `traceback_ai` and get plain English explanations of your errors, instantly.

## Features

✨ **Zero-config installation** - Just import and go  
🏠 **Privacy-first** - Uses local Ollama by default (no data leaves your machine)  
☁️ **Cloud fallback** - Seamlessly falls back to OpenAI if needed  
🔒 **Automatic scrubbing** - Removes sensitive paths and credentials before sending to AI  
🎯 **Actionable insights** - Get 2-3 sentence explanations with suggested fixes  
⚡ **Synchronous** - Explanations print before your program exits  

## Quick Start

### Installation

```bash
pip install traceback-ai
```

### Usage

Add one line to the top of your Python script:

```python
import traceback_ai

# Your code here
def divide(a, b):
    return a / b

result = divide(10, 0)  # This will trigger an error
```

**Output:**

```
Traceback (most recent call last):
  File "example.py", line 8, in <module>
    result = divide(10, 0)
  File "example.py", line 5, in divide
    return a / b
ZeroDivisionError: division by zero

======================================================================
🤖 AI Explanation:
======================================================================
[via Ollama/mistral]
The error occurs because you're attempting to divide by zero, which is 
mathematically undefined and not allowed in Python. To fix this, add a 
check before the division: `if b != 0: return a / b` or handle the error 
with a try-except block to provide a meaningful response.
======================================================================
```

That's it! No configuration, no API keys required (if using Ollama).

## Setup AI Backend

### Option 1: Ollama (Recommended - Free & Local)

**Why Ollama?**
- 100% free and open source
- Runs entirely on your machine (no internet required)
- Your code never leaves your computer
- Fast and reliable

**Installation:**

```bash
# Install Ollama
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows - download from https://ollama.ai/

# Pull the model
ollama pull mistral

# Start the server (runs in background)
ollama serve
```

### Option 2: OpenAI (Cloud-based)

**Setup:**

```bash
# Get your API key from https://platform.openai.com/api-keys
export OPENAI_API_KEY="sk-your-key-here"
```

The library will automatically use OpenAI if Ollama is not available.

## Configuration

All configuration is done via environment variables (optional):

```bash
# Ollama settings
export TRACEBACK_AI_OLLAMA_MODEL="mistral"  # or llama2, codellama, etc.

# OpenAI settings
export TRACEBACK_AI_OPENAI_MODEL="gpt-4o-mini"  # or gpt-4, gpt-3.5-turbo
export OPENAI_API_KEY="sk-your-key-here"
```

## Advanced Usage

### Manual Control

```python
import traceback_ai

# Disable temporarily
traceback_ai.uninstall()

# Some code where you don't want AI explanations
dangerous_operation()

# Re-enable
traceback_ai.install()
```

### Custom Error Handling

```python
import traceback_ai

# Your custom exception handling can still work
try:
    risky_operation()
except Exception as e:
    # Handle error your way
    log_error(e)
    # Then re-raise to get AI explanation
    raise
```

## How It Works

1. **Exception Hook**: Installs a custom `sys.excepthook` on import
2. **Original Traceback**: Prints the standard Python traceback first
3. **Scrubbing**: Removes sensitive info (file paths, credentials, IPs)
4. **AI Query**: Sends scrubbed traceback to Ollama (or OpenAI as fallback)
5. **Explanation**: Displays plain English explanation with actionable advice

## Privacy & Security

traceback.ai takes privacy seriously:

- **Local-first**: Defaults to Ollama (runs on your machine)
- **Automatic scrubbing**: Removes:
  - Absolute file paths → `/path/to/project`
  - Home directories → `~`
  - Environment variables and secrets → `AWS_KEY=****`
  - IP addresses → `[IP_ADDRESS]`
  - Database credentials → `postgres://user:****@host/db`
- **No telemetry**: We don't collect any usage data
- **Open source**: Audit the code yourself

## Examples

### Example 1: Import Error

```python
import traceback_ai
import nonexistent_module
```

**AI Explanation:**
> The error occurs because Python cannot find a module named 'nonexistent_module' 
> in your environment. Install the missing package using `pip install nonexistent_module` 
> or check for typos in the import statement.

### Example 2: Type Error

```python
import traceback_ai

def greet(name):
    return "Hello, " + name

greet(42)
```

**AI Explanation:**
> This error happens because you're trying to concatenate a string with an integer,
> which Python doesn't allow. Convert the integer to a string first using `str(42)` 
> or use f-strings: `f"Hello, {name}"`.

### Example 3: Attribute Error

```python
import traceback_ai

class Dog:
    def __init__(self, name):
        self.name = name

my_dog = Dog("Buddy")
print(my_dog.breed)  # Dog doesn't have 'breed' attribute
```

**AI Explanation:**
> The Dog object doesn't have a 'breed' attribute defined. Add it to the `__init__` 
> method (`self.breed = breed`) or check if you meant to access a different attribute 
> like 'name'.

## Supported Models

### Ollama (Local)
- `mistral` (recommended, default)
- `llama2`
- `codellama`
- `mixtral`
- Any other model from [Ollama library](https://ollama.ai/library)

### OpenAI (Cloud)
- `gpt-4o-mini` (recommended, default, fast and cheap)
- `gpt-4o`
- `gpt-4-turbo`
- `gpt-3.5-turbo`

## Limitations

- Only intercepts **unhandled exceptions** (exceptions that would normally crash your program)
- Requires an AI backend (Ollama or OpenAI)
- AI explanations may occasionally be incorrect (use your judgment!)
- Network timeout: 30 seconds (configurable in source code)

## Development

### Local Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/traceback-ai.git
cd traceback-ai

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black traceback_ai/

# Type checking
mypy traceback_ai/
```

### Project Structure

```
traceback-ai/
├── traceback_ai/
│   ├── __init__.py       # Main module, exception hook
│   ├── ai_explainer.py   # AI backend integration
│   └── scrubber.py       # Sensitive data removal
├── examples/
│   ├── simple_error.py
│   ├── import_error.py
│   └── complex_error.py
├── tests/
│   ├── test_scrubber.py
│   └── test_ai_explainer.py
├── setup.py
├── pyproject.toml
├── README.md
└── LICENSE
```

## Contributing

Contributions are welcome! Areas for improvement:

- Additional AI backends (Anthropic Claude, local transformers, etc.)
- Better prompt engineering for more helpful explanations
- Configuration file support (`.tracebackai.yml`)
- Async mode for web applications
- Integration with logging frameworks
- Web dashboard for error history
- VSCode extension

## Roadmap

- [ ] Support for more AI backends (Anthropic Claude, Google Gemini)
- [ ] Configuration file support
- [ ] Async mode for better performance
- [ ] Web UI for error history and analytics
- [ ] Integration with popular logging frameworks (loguru, structlog)
- [ ] Plugin system for custom scrubbers
- [ ] Multi-language support (explain errors in different languages)

## FAQ

**Q: Does this slow down my program?**  
A: Only when an unhandled exception occurs. The AI call happens after your program 
would normally exit, so there's no performance impact on successful runs.

**Q: Will my code be sent to OpenAI?**  
A: Only if you configure OpenAI as a backend and Ollama is not available. By default, 
everything stays local with Ollama. Sensitive information is always scrubbed first.

**Q: Can I use this in production?**  
A: It's designed for development and debugging. For production, consider using proper 
error tracking (Sentry, Rollbar) and only enable traceback.ai in development environments.

**Q: Does it work with all Python versions?**  
A: Requires Python 3.8+. Tested on 3.8, 3.9, 3.10, 3.11, and 3.12.

**Q: Can I customize the AI prompt?**  
A: Currently not configurable, but you can fork the repo and modify `ai_explainer.py`. 
We plan to add configuration support in a future release.

## License

MIT License - see [LICENSE](LICENSE) for details.

## Acknowledgments

Built with ❤️ by developers who are tired of googling error messages.

Powered by:
- [Ollama](https://ollama.ai/) - Local LLM runtime
- [OpenAI](https://openai.com/) - Cloud AI models
- Python's standard library (no external dependencies!)

---

**Star ⭐ this repo if traceback.ai saved you time!**
