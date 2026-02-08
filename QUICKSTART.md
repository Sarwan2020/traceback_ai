# traceback.ai Quick Start Guide

Get up and running with AI-powered error explanations in 2 minutes!

## Step 1: Install traceback.ai

```bash
pip install traceback-ai
```

## Step 2: Set Up an AI Backend

### Option A: Ollama (Recommended - Free & Local)

```bash
# Install Ollama from https://ollama.ai
# Then:
ollama pull mistral
ollama serve
```

### Option B: OpenAI (Cloud)

```bash
export OPENAI_API_KEY="sk-your-key-here"
```

## Step 3: Use It!

Add this one line to any Python script:

```python
import traceback_ai

# Your code here - errors will now get AI explanations!
result = 10 / 0
```

## That's It!

Run your script and see AI-powered explanations for any errors.

## Need Help?

- 📖 [Full Documentation](README.md)
- 💡 [Examples](examples/)
- 🐛 [Report Issues](https://github.com/yourusername/traceback-ai/issues)

## Next Steps

- Try the [example scripts](examples/) to see different error types
- Learn about [manual control](examples/manual_control.py)
- Check out [configuration options](README.md#configuration)
- Read about [privacy & security](README.md#privacy--security)

Happy debugging! 🎉
