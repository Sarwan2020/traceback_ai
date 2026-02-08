# Changelog

All notable changes to traceback.ai will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- Configuration file support (.tracebackai.yml)
- Additional AI backends (Anthropic Claude, Google Gemini)
- Async mode for web applications
- Web UI dashboard
- IDE integrations (VSCode, PyCharm)

## [0.1.0] - 2026-02-08

### Added
- Initial release of traceback.ai
- Custom `sys.excepthook` for automatic exception interception
- AI explanation generation using LLMs
- Ollama local LLM support (primary backend)
- OpenAI API support (fallback backend)
- Automatic traceback scrubbing for privacy:
  - File path sanitization
  - Environment variable masking
  - IP address removal
  - Database credential masking
- Synchronous AI calls for CLI scripts
- Manual control via `install()` and `uninstall()` methods
- Zero external dependencies (uses Python stdlib only)
- Comprehensive documentation and examples
- Test suite with pytest
- Packaging for PyPI

### Features
- One-line import activation: `import traceback_ai`
- Privacy-first design with local Ollama as default
- Fallback chain: Ollama → OpenAI → Setup instructions
- Robust error handling (doesn't crash on AI backend failures)
- Environment variable configuration:
  - `TRACEBACK_AI_OLLAMA_MODEL`
  - `TRACEBACK_AI_OPENAI_MODEL`
  - `OPENAI_API_KEY`

### Documentation
- Comprehensive README with examples
- Quick start guide
- Example scripts for common error types
- Contributing guidelines
- MIT License

### Examples Included
- Simple errors (ZeroDivisionError)
- Type errors (string + int)
- Import errors (missing modules)
- Attribute errors (non-existent attributes)
- Key errors (missing dict keys)
- Index errors (list out of bounds)
- Complex nested errors
- Manual control demonstration

[Unreleased]: https://github.com/yourusername/traceback-ai/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/yourusername/traceback-ai/releases/tag/v0.1.0
