"""
AI Explanation Module

Handles communication with AI backends (Ollama and OpenAI) to generate
plain English explanations of Python tracebacks.

Priority order:
1. Local Ollama (if available)
2. OpenAI API (if OPENAI_API_KEY is set)
3. Helpful error message if neither is available
"""

import os
import json
import urllib.request
import urllib.error
import sys
import time
import threading
from typing import Optional


# Configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = os.environ.get("TRACEBACK_AI_OLLAMA_MODEL", "mistral")
OPENAI_MODEL = os.environ.get("TRACEBACK_AI_OPENAI_MODEL", "gpt-4o-mini")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

# Timeout for API requests (in seconds)
REQUEST_TIMEOUT = 30

# Spinner animation
SPINNER_FRAMES = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']


class Spinner:
    """A simple terminal spinner for showing loading progress."""
    
    def __init__(self, message="Loading"):
        self.message = message
        self.running = False
        self.thread = None
    
    def _spin(self):
        """Internal method that runs in a separate thread to animate the spinner."""
        idx = 0
        while self.running:
            sys.stdout.write(f'\r{SPINNER_FRAMES[idx]} {self.message}...')
            sys.stdout.flush()
            idx = (idx + 1) % len(SPINNER_FRAMES)
            time.sleep(0.1)
        # Clear the spinner line
        sys.stdout.write('\r' + ' ' * (len(self.message) + 10) + '\r')
        sys.stdout.flush()
    
    def start(self):
        """Start the spinner animation."""
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._spin, daemon=True)
            self.thread.start()
    
    def stop(self):
        """Stop the spinner animation."""
        if self.running:
            self.running = False
            if self.thread:
                self.thread.join(timeout=0.5)


def create_prompt(traceback: str) -> str:
    """
    Create a prompt for the AI model to explain the traceback.
    
    Args:
        traceback: The (scrubbed) traceback string
        
    Returns:
        A well-formatted prompt asking for a concise explanation
    """
    prompt = f"""You are a helpful Python debugging assistant. A developer encountered the following error traceback:

{traceback}

Please provide a concise 2-3 sentence explanation that:
1. Identifies the root cause of the error in plain English
2. Suggests a practical fix or next step to resolve it
3. Gives the line number where the error is occurring
4. Avoid technical jargon; explain as if to a beginner programmer

Keep your response clear, actionable, and beginner-friendly. Do not repeat the full traceback."""
    
    return prompt


def try_ollama(traceback: str, spinner: Optional[Spinner] = None) -> Optional[str]:
    """
    Try to get an explanation from a local Ollama instance.
    
    Args:
        traceback: The traceback string to explain
        spinner: Optional spinner to show loading status
        
    Returns:
        The AI explanation if successful, None otherwise
    """
    try:
        if spinner:
            spinner.message = "Asking Ollama"
        
        prompt = create_prompt(traceback)
        
        # Prepare the request payload for Ollama
        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "num_predict": 200  # Limit response length
            }
        }
        
        # Make the request
        req = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(payload).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as response:
            result = json.loads(response.read().decode('utf-8'))
            
            if 'response' in result:
                return result['response'].strip()
            
    except urllib.error.URLError:
        # Ollama is not running or not available
        return None
    except Exception as e:
        # Any other error (JSON parsing, timeout, etc.)
        print(f"[traceback.ai] Ollama error: {e}")
        return None
    
    return None


def try_openai(traceback: str, spinner: Optional[Spinner] = None) -> Optional[str]:
    """
    Try to get an explanation from OpenAI's API.
    
    Args:
        traceback: The traceback string to explain
        spinner: Optional spinner to show loading status
        
    Returns:
        The AI explanation if successful, None otherwise
    """
    if not OPENAI_API_KEY:
        return None
    
    try:
        if spinner:
            spinner.message = "Asking OpenAI"
        
        prompt = create_prompt(traceback)
        
        # Prepare the request payload for OpenAI
        payload = {
            "model": OPENAI_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
            "max_tokens": 200
        }
        
        # Make the request
        req = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=json.dumps(payload).encode('utf-8'),
            headers={
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {OPENAI_API_KEY}'
            }
        )
        
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as response:
            result = json.loads(response.read().decode('utf-8'))
            
            if 'choices' in result and len(result['choices']) > 0:
                message = result['choices'][0].get('message', {})
                content = message.get('content', '').strip()
                return content
            
    except urllib.error.HTTPError as e:
        print(f"[traceback.ai] OpenAI API error: {e.code} {e.reason}")
        return None
    except Exception as e:
        print(f"[traceback.ai] OpenAI error: {e}")
        return None
    
    return None


def get_setup_instructions() -> str:
    """
    Generate helpful setup instructions when no AI backend is available.
    
    Returns:
        A formatted string with setup instructions
    """
    instructions = """
No AI backend is currently available. To use traceback.ai, set up one of these:

Option 1: Ollama (Recommended - Free & Local)
  1. Install Ollama: https://ollama.ai/
  2. Run: ollama pull mistral
  3. Start: ollama serve
  
Option 2: OpenAI API (Cloud-based)
  1. Get an API key: https://platform.openai.com/api-keys
  2. Set environment variable: export OPENAI_API_KEY=your-key-here

Environment Variables:
  TRACEBACK_AI_OLLAMA_MODEL  - Ollama model name (default: mistral)
  TRACEBACK_AI_OPENAI_MODEL  - OpenAI model name (default: gpt-4o-mini)
  OPENAI_API_KEY             - Your OpenAI API key
"""
    return instructions.strip()


def get_ai_explanation(traceback: str) -> str:
    """
    Get an AI explanation of the traceback, trying multiple backends.
    
    This function tries backends in order:
    1. Ollama (local)
    2. OpenAI (cloud)
    3. Setup instructions if neither is available
    
    Args:
        traceback: The traceback string to explain
        
    Returns:
        An explanation string (either from AI or setup instructions)
    """
    spinner = Spinner("Thinking")
    spinner.start()
    
    try:
        # Try Ollama first (local, free, private)
        explanation = try_ollama(traceback, spinner)
        if explanation:
            spinner.stop()
            return f"[via Ollama/{OLLAMA_MODEL}]\n{explanation}"
        
        # Fall back to OpenAI if available
        explanation = try_openai(traceback, spinner)
        if explanation:
            spinner.stop()
            return f"[via OpenAI/{OPENAI_MODEL}]\n{explanation}"
        
        # Neither backend is available
        spinner.stop()
        return get_setup_instructions()
    finally:
        spinner.stop()
