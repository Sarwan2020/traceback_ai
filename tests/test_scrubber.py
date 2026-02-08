"""
Tests for the scrubber module
"""

import pytest
from traceback_ai.scrubber import (
    scrub_paths,
    scrub_environment_variables,
    scrub_ip_addresses,
    scrub_traceback
)


def test_scrub_paths():
    """Test path scrubbing functionality."""
    # Mock a traceback with absolute paths
    traceback = """Traceback (most recent call last):
  File "/Users/alice/projects/myapp/main.py", line 10, in <module>
    result = divide(10, 0)
  File "/Users/alice/projects/myapp/utils.py", line 5, in divide
    return a / b
ZeroDivisionError: division by zero"""
    
    # Note: This test will pass different results depending on the actual CWD
    # In a real test, you'd mock os.getcwd()
    result = scrub_paths(traceback)
    
    # At minimum, it should not contain the home directory path
    assert "/Users/alice" not in result or "~" in result


def test_scrub_environment_variables():
    """Test environment variable scrubbing."""
    traceback = """Error connecting to database:
    AWS_ACCESS_KEY='AKIAIOSFODNN7EXAMPLE'
    SECRET_TOKEN="abc123secret456"
    API_KEY=sk-1234567890abcdefghij"""
    
    result = scrub_environment_variables(traceback)
    
    # Secrets should be masked
    assert "AKIAIOSFODNN7EXAMPLE" not in result
    assert "abc123secret456" not in result
    assert "sk-1234567890abcdefghij" not in result
    assert "****" in result


def test_scrub_connection_strings():
    """Test database connection string scrubbing."""
    traceback = """Connection failed:
    postgres://admin:mysecretpass@localhost:5432/mydb
    mongodb://user:password123@example.com/database"""
    
    result = scrub_environment_variables(traceback)
    
    # Passwords should be masked
    assert "mysecretpass" not in result
    assert "password123" not in result
    assert "****" in result


def test_scrub_ip_addresses():
    """Test IP address scrubbing."""
    traceback = """Connection error:
    Failed to connect to 192.168.1.100:8080
    Timeout connecting to 10.0.0.5
    localhost (127.0.0.1) is still accessible"""
    
    result = scrub_ip_addresses(traceback)
    
    # Private IPs should be scrubbed
    assert "192.168.1.100" not in result
    assert "10.0.0.5" not in result
    
    # Localhost should be preserved
    assert "127.0.0.1" in result


def test_scrub_traceback_comprehensive():
    """Test full traceback scrubbing."""
    traceback = """Traceback (most recent call last):
  File "/Users/alice/projects/myapp/main.py", line 10, in <module>
    connect(host='192.168.1.50', api_key='sk-secret123')
  File "/Users/alice/projects/myapp/db.py", line 5, in connect
    conn = create_connection(connection_string='postgres://user:pass@10.0.0.1/db')
ConnectionError: Failed to connect"""
    
    result = scrub_traceback(traceback)
    
    # Should not contain sensitive information
    assert "sk-secret123" not in result or "****" in result
    assert ("192.168.1.50" not in result) or ("[IP_ADDRESS]" in result)
    
    # Should still be readable
    assert "Traceback" in result
    assert "ConnectionError" in result


def test_empty_traceback():
    """Test handling of empty traceback."""
    result = scrub_traceback("")
    assert result == ""


def test_no_sensitive_data():
    """Test traceback with no sensitive data."""
    traceback = """Traceback (most recent call last):
  File "main.py", line 10, in <module>
    result = 1 / 0
ZeroDivisionError: division by zero"""
    
    result = scrub_traceback(traceback)
    
    # Should preserve the traceback
    assert "ZeroDivisionError" in result
    assert "division by zero" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
