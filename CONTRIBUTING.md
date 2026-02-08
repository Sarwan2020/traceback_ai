# Contributing to traceback.ai

Thank you for considering contributing to traceback.ai! 🎉

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your Python version and OS
- Example code that triggers the issue

### Suggesting Features

Feature suggestions are welcome! Please open an issue describing:
- The problem your feature would solve
- How you envision it working
- Any alternative solutions you've considered

### Code Contributions

1. **Fork the repository**

2. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Write clear, commented code
   - Follow PEP 8 style guidelines
   - Add tests for new functionality
   - Update documentation as needed

4. **Test your changes**
   ```bash
   # Install dev dependencies
   pip install -e ".[dev]"
   
   # Run tests
   pytest
   
   # Format code
   black traceback_ai/
   
   # Type checking
   mypy traceback_ai/
   ```

5. **Commit your changes**
   ```bash
   git commit -m "Add feature: your feature description"
   ```

6. **Push and create a Pull Request**
   ```bash
   git push origin feature/your-feature-name
   ```

## Development Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/traceback-ai.git
cd traceback-ai

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Install pre-commit hooks (optional but recommended)
pip install pre-commit
pre-commit install
```

## Code Style

- Follow PEP 8
- Use type hints where appropriate
- Write docstrings for all public functions/classes
- Keep functions focused and small
- Add comments for complex logic

## Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for high test coverage

## Areas for Contribution

We especially welcome contributions in these areas:

- **Additional AI backends** (Anthropic Claude, Google Gemini, etc.)
- **Better prompt engineering** for clearer explanations
- **Configuration system** (config files, CLI flags)
- **Async support** for web applications
- **Web UI** for error history
- **IDE integrations** (VSCode, PyCharm)
- **Documentation improvements**
- **Example scripts** for different error types
- **Performance optimizations**

## Questions?

Feel free to open an issue for any questions about contributing!

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
