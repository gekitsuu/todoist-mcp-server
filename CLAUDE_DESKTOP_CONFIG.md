# Claude Desktop Configuration

## Quick Setup

### Step 1: Locate Your Config File

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

### Step 2: Edit the Config

Open the file in your text editor and add the Todoist MCP server configuration.

If the file is empty or doesn't exist, create it with this content:

```json
{
  "mcpServers": {
    "todoist": {
      "command": "/Users/adamglenn/repos/todoist-mcp-server/venv/bin/python",
      "args": ["-m", "todoist_mcp.server"],
      "env": {
        "TODOIST_API_TOKEN": "ffd5500d6b80c02af9602fb234348e17d13e055c"
      }
    }
  }
}
```

If you already have other MCP servers configured, just add the "todoist" entry:

```json
{
  "mcpServers": {
    "existing-server": {
      ...existing config...
    },
    "todoist": {
      "command": "/Users/adamglenn/repos/todoist-mcp-server/venv/bin/python",
      "args": ["-m", "todoist_mcp.server"],
      "env": {
        "TODOIST_API_TOKEN": "ffd5500d6b80c02af9602fb234348e17d13e055c"
      }
    }
  }
}
```

### Step 3: Restart Claude Desktop

**Important**: Fully quit Claude Desktop (not just close the window), then restart it.

### Step 4: Test It!

Open a new conversation and try:

```
"Show me my Todoist projects"
```

or

```
"What tasks do I have for today?"
```

## Troubleshooting

### Server Not Showing Up

1. **Check JSON syntax**: Make sure your config file is valid JSON
   - No trailing commas
   - All quotes are double quotes
   - Proper bracket matching

2. **Check file path**: Make sure the Python path is correct
   ```bash
   ls -la /Users/adamglenn/repos/todoist-mcp-server/venv/bin/python
   ```

3. **Check Claude logs**:
   - macOS: `~/Library/Logs/Claude/`
   - Look for MCP connection errors

### "Tool Not Available" Errors

- The server likely isn't starting
- Check that your API token is correct
- Try restarting Claude Desktop again

### Still Having Issues?

Create a test file to verify your setup:

```bash
cd /Users/adamglenn/repos/todoist-mcp-server
source venv/bin/activate
python test_basic.py
```

This should confirm all dependencies are installed.

## Alternative: System Python

If you prefer to install globally instead of using a venv:

```bash
# Install globally (not recommended but works)
pip install todoist-api-python mcp python-dotenv

# Then use system Python in config
{
  "mcpServers": {
    "todoist": {
      "command": "python3",
      "args": ["-m", "todoist_mcp.server"],
      "env": {
        "TODOIST_API_TOKEN": "your_token_here"
      }
    }
  }
}
```

## Using with Claude Code (CLI)

If you're using the `claude-code` CLI instead of Claude Desktop, you can configure it via your MCP settings file (location varies by setup).

Alternatively, set the environment variable:

```bash
export TODOIST_API_TOKEN=ffd5500d6b80c02af9602fb234348e17d13e055c
```

Then run:

```bash
python -m todoist_mcp.server
```

## Security Note

Your API token gives full access to your Todoist account. Keep it secure:
- Don't commit `.env` or config files with tokens to git
- Use environment variables for shared machines
- Regenerate your token if it's ever exposed

## Next Steps

Once configured, check out:
- [EXAMPLES.md](EXAMPLES.md) - Usage examples
- [README.md](README.md) - Full documentation
