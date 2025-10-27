# Quick Start Guide

Get up and running with the Todoist MCP server in 5 minutes.

## Step 1: Get Your Todoist API Token

1. Go to https://todoist.com/app/settings/integrations/developer
2. Scroll down to "API token"
3. Copy your token

## Step 2: Install

```bash
# Clone the repository
git clone https://github.com/yourusername/todoist-mcp-server.git
cd todoist-mcp-server

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install
pip install -e .
```

## Step 3: Configure

```bash
# Create .env file
cp .env.example .env

# Edit .env and add your token
echo "TODOIST_API_TOKEN=your_token_here" > .env
```

## Step 4: Add to Claude Desktop

Edit your Claude Desktop config:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

Add this configuration:

```json
{
  "mcpServers": {
    "todoist": {
      "command": "python",
      "args": ["-m", "todoist_mcp.server"],
      "env": {
        "TODOIST_API_TOKEN": "your_actual_token_here"
      }
    }
  }
}
```

**Important**: Replace `your_actual_token_here` with your real token!

## Step 5: Restart Claude

Completely quit and restart Claude Desktop.

## Step 6: Test It!

Open a conversation with Claude and try:

```
You: "Show me my Todoist projects"
```

If it works, you should see your Todoist projects listed!

## First Tasks to Try

1. **View today's tasks**:
   ```
   "What tasks do I have for today?"
   ```

2. **Create a test task**:
   ```
   "Create a task called 'Test MCP integration' due today"
   ```

3. **Complete the task**:
   ```
   "Mark the test task as complete"
   ```

4. **View your projects**:
   ```
   "Show me all my Todoist projects"
   ```

## Troubleshooting

### MCP server not showing up?

1. Check that your `claude_desktop_config.json` syntax is valid JSON
2. Make sure the token in the config matches your actual Todoist token
3. Restart Claude Desktop completely (don't just close the window)
4. Check Claude's logs:
   - macOS: `~/Library/Logs/Claude/`
   - Windows: `%APPDATA%\Claude\logs\`

### "TODOIST_API_TOKEN not set" error?

- Double-check the token in `claude_desktop_config.json`
- Make sure there are no extra spaces or quotes around the token
- Verify the token is still valid at https://todoist.com/app/settings/integrations/developer

### Python not found?

Make sure you're using the full path to Python in the config:

```json
{
  "mcpServers": {
    "todoist": {
      "command": "/full/path/to/venv/bin/python",
      "args": ["-m", "todoist_mcp.server"],
      ...
    }
  }
}
```

To find your Python path:
```bash
which python  # macOS/Linux
where python  # Windows
```

## Next Steps

- Check out [EXAMPLES.md](EXAMPLES.md) for usage examples
- Read the full [README.md](README.md) for all features
- Start managing your tasks conversationally!

## Quick Reference

**Available tools:**
- `todoist_get_tasks` - View tasks with filters
- `todoist_create_task` - Create new tasks
- `todoist_update_task` - Update existing tasks
- `todoist_complete_task` - Mark tasks complete
- `todoist_get_projects` - List projects
- `todoist_get_labels` - List labels

You don't need to remember these - just talk to Claude naturally!
