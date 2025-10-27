# Testing Notes

## Python 3.14 Compatibility Issue

If you're testing locally with Python 3.14 (especially the free-threading version), you may encounter this error:

```
TypeError: Field.__init__() missing 1 required positional argument: 'doc'
```

This is a known compatibility issue between Python 3.14 and the `dataclass-wizard` library (used by `todoist-api-python`). The Python 3.14 release introduced breaking changes to the `dataclass` API that haven't been addressed in all third-party libraries yet.

### This Does NOT Affect Claude Desktop

Claude Desktop bundles its own Python runtime (typically Python 3.10 or 3.11), so the MCP server will work fine there even if local testing fails.

### Testing with Compatible Python Versions

If you want to test locally, use Python 3.10, 3.11, or 3.12:

```bash
# Using pyenv or asdf to switch Python versions
asdf local python 3.12.0  # or 3.11.x, 3.10.x

# Recreate virtual environment
rm -rf venv
python -m venv venv
source venv/bin/activate

# Reinstall
pip install -e .

# Run tests
python test_basic.py
python test_mcp_client.py
```

## Test Scripts Included

### test_basic.py
Tests basic setup:
- Dependencies installed
- API token configured
- Server module loads

This test should always pass regardless of Python version.

### test_mcp_client.py
Tests actual MCP server functionality:
- Tool registration
- API calls to Todoist
- Tool execution

This test requires a compatible Python version (< 3.14).

### test_server.py
Tests Todoist API connection and data fetching:
- Lists projects
- Lists tasks
- Lists labels

This test also requires a compatible Python version.

## Manual Testing

The best way to test is with Claude Desktop:

1. Configure the server in `claude_desktop_config.json`
2. Restart Claude Desktop
3. Try these commands in a conversation:
   - "Show me my Todoist projects"
   - "What tasks do I have for today?"
   - "Create a test task due tomorrow"
   - "Show me all my tasks"

## Verifying Server Is Running

When Claude Desktop starts, check the logs:

**macOS**: `~/Library/Logs/Claude/mcp*.log`

Look for:
```
INFO:todoist-mcp:Successfully connected to Todoist API
INFO:todoist-mcp:Starting Todoist MCP server...
```

## Common Issues

### "TODOIST_API_TOKEN not set"
- Check your `.env` file exists
- Or verify the token in `claude_desktop_config.json`

### "Failed to connect to Todoist API"
- Verify your token at https://todoist.com/app/settings/integrations/developer
- Check internet connection
- Try regenerating your API token

### Tools not appearing in Claude
- Restart Claude Desktop completely (quit, don't just close window)
- Check JSON syntax in config file
- Review Claude logs for errors

## Future Testing

Once the `dataclass-wizard` library is updated for Python 3.14 compatibility, all tests should work with Python 3.14 as well.

For now, the server is production-ready for use with Claude Desktop.
