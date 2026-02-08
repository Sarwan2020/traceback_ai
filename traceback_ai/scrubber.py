"""
Traceback Scrubber

Removes or masks sensitive information from tracebacks before sending
them to AI models. This protects user privacy and prevents leaking
sensitive paths, credentials, or other personal information.
"""

import os
import re
from pathlib import Path


def get_cwd_replacement() -> str:
    """
    Get a placeholder for the current working directory.
    
    Returns:
        A sanitized path placeholder
    """
    return "/path/to/project"


def scrub_paths(traceback: str) -> str:
    """
    Replace absolute paths with relative or sanitized versions.
    
    This function:
    - Replaces the current working directory with a placeholder
    - Replaces the user's home directory with ~
    - Preserves relative path structure for context
    
    Args:
        traceback: The original traceback string
        
    Returns:
        The traceback with paths scrubbed
    """
    # Get the current working directory
    cwd = os.getcwd()
    
    # Get the user's home directory
    home = str(Path.home())
    
    # Replace CWD with placeholder (do this first, as it's more specific)
    result = traceback.replace(cwd, get_cwd_replacement())
    
    # Replace home directory with ~
    result = result.replace(home, "~")
    
    return result


def scrub_environment_variables(traceback: str) -> str:
    """
    Remove or mask environment variable values that might appear in tracebacks.
    
    Common patterns:
    - API keys (AWS_ACCESS_KEY, OPENAI_API_KEY, etc.)
    - Tokens and secrets
    - Database URLs with credentials
    
    Args:
        traceback: The traceback string
        
    Returns:
        The traceback with environment variables scrubbed
    """
    # Pattern to match common secret/key variable names and their values
    # Matches things like: AWS_ACCESS_KEY='AKIAI...' or TOKEN="abc123"
    secret_pattern = re.compile(
        r'((?:API_KEY|SECRET|TOKEN|PASSWORD|CREDENTIAL|ACCESS_KEY|SECRET_KEY)'
        r'\s*[=:]\s*["\']?)([^"\')\s]+)(["\']?)',
        re.IGNORECASE
    )
    
    def replace_secret(match):
        prefix = match.group(1)
        value = match.group(2)
        suffix = match.group(3)
        # Mask the value
        masked = value[:4] + '****' if len(value) > 4 else '****'
        return f"{prefix}{masked}{suffix}"
    
    result = secret_pattern.sub(replace_secret, traceback)
    
    # Also scrub connection strings with embedded credentials
    # Pattern: postgres://user:pass@host/db or mongodb://user:pass@host/db
    conn_pattern = re.compile(
        r'((?:postgres|mysql|mongodb|redis)://[^:]+:)([^@]+)(@)',
        re.IGNORECASE
    )
    
    def replace_conn_password(match):
        return f"{match.group(1)}****{match.group(3)}"
    
    result = conn_pattern.sub(replace_conn_password, result)
    
    return result


def scrub_ip_addresses(traceback: str) -> str:
    """
    Replace IP addresses with placeholders to protect network topology.
    
    Args:
        traceback: The traceback string
        
    Returns:
        The traceback with IP addresses scrubbed
    """
    # Match IPv4 addresses (except localhost/loopback)
    ipv4_pattern = re.compile(
        r'\b(?!127\.0\.0\.1\b)(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
    )
    
    result = ipv4_pattern.sub('[IP_ADDRESS]', traceback)
    
    # We keep localhost and 127.0.0.1 as they're not sensitive
    
    return result


def scrub_usernames(traceback: str) -> str:
    """
    Replace usernames in file paths (already handled by home directory scrubbing).
    
    This is a placeholder for additional username scrubbing if needed.
    
    Args:
        traceback: The traceback string
        
    Returns:
        The traceback with usernames scrubbed
    """
    # Most username scrubbing is already handled by home directory replacement
    # in scrub_paths(). This function is here for extensibility.
    return traceback


def scrub_terminal_info(traceback: str) -> str:
    """
    Replace terminal-specific information like usernames, hostnames, and prompts.
    
    This is useful when recording demos or sharing terminal output where you
    don't want to expose your system details.
    
    Scrubs:
    - Username@hostname patterns (e.g., user@macbook-pro)
    - Terminal prompts (e.g., (venv) user@host:~$)
    - Standalone usernames in paths
    
    Args:
        traceback: The traceback or terminal output string
        
    Returns:
        The output with terminal info scrubbed
    """
    result = traceback
    
    # Get the current username from the home directory
    home = str(Path.home())
    username = os.path.basename(home)
    
    # Get hostname if available
    hostname = os.environ.get('HOSTNAME', '')
    
    # Also try to get from computername on macOS
    if not hostname:
        try:
            import socket
            hostname = socket.gethostname()
        except:
            pass
    
    # Replace username@hostname patterns
    if username and hostname:
        # Match patterns like: username@hostname, username@Hostname, etc.
        # This handles various capitalizations
        pattern = re.compile(
            re.escape(username) + r'@' + re.escape(hostname.split('.')[0]),
            re.IGNORECASE
        )
        result = pattern.sub('user@hostname', result)
    
    # Replace standalone username occurrences (but be careful not to over-replace)
    if username and len(username) > 2:  # Avoid replacing very short usernames
        # Replace username in paths that weren't caught by home directory scrubbing
        result = result.replace(f'/{username}/', '/user/')
        result = result.replace(f'Users/{username}', 'Users/user')
        result = result.replace(f'home/{username}', 'home/user')
        
        # Replace in terminal prompts like: username@host or (venv) username
        result = re.sub(
            r'\b' + re.escape(username) + r'@[\w-]+',
            'user@hostname',
            result,
            flags=re.IGNORECASE
        )
    
    # Replace common terminal prompt patterns
    # Patterns like: (venv) user@host:~/path$
    result = re.sub(
        r'\([^)]+\)\s+[\w-]+@[\w-]+',
        '(venv) user@hostname',
        result
    )
    
    return result


def scrub_traceback(traceback: str) -> str:
    """
    Main scrubbing function that applies all scrubbing rules.
    
    This function applies multiple scrubbing passes to remove:
    - Absolute file paths (replaced with placeholders)
    - Environment variables and secrets
    - IP addresses
    - Terminal usernames and hostnames
    - Other potentially sensitive information
    
    Args:
        traceback: The original traceback string
        
    Returns:
        A scrubbed version safe to send to external AI services
    """
    # Apply scrubbing functions in order
    result = traceback
    
    # First, scrub paths (this is usually the most important)
    result = scrub_paths(result)
    
    # Then scrub any secrets/credentials
    result = scrub_environment_variables(result)
    
    # Scrub IP addresses
    result = scrub_ip_addresses(result)
    
    # Scrub terminal info (usernames, hostnames, prompts)
    result = scrub_terminal_info(result)
    
    # Scrub usernames (if any remain after path scrubbing)
    result = scrub_usernames(result)
    
    return result
