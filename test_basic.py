#!/usr/bin/env python
"""Basic test to verify dependencies and configuration."""

import os
import sys

print("=" * 60)
print("Basic Setup Test")
print("=" * 60)

# Check Python version
print(f"\nPython version: {sys.version}")

# Check imports
print("\nChecking dependencies...")
try:
    import mcp
    print("✓ mcp package installed")
except ImportError as e:
    print(f"❌ mcp package missing: {e}")
    sys.exit(1)

try:
    import todoist_api_python
    print("✓ todoist-api-python package installed")
except ImportError as e:
    print(f"❌ todoist-api-python package missing: {e}")
    sys.exit(1)

try:
    from dotenv import load_dotenv
    print("✓ python-dotenv package installed")
    load_dotenv()
except ImportError as e:
    print(f"❌ python-dotenv package missing: {e}")
    sys.exit(1)

# Check for API token
api_token = os.getenv("TODOIST_API_TOKEN")
if not api_token:
    print("\n❌ ERROR: TODOIST_API_TOKEN not found in .env file")
    sys.exit(1)

print("✓ TODOIST_API_TOKEN found in environment")
print(f"  Token: {api_token[:10]}...{api_token[-4:]} (masked)")

# Check server module
print("\nChecking server module...")
try:
    from todoist_mcp import server
    print("✓ todoist_mcp.server module loads successfully")
except Exception as e:
    print(f"❌ Error loading server module: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("✅ Basic setup complete!")
print("=" * 60)
print("\nThe MCP server should be ready to use.")
print("\nTo configure with Claude Desktop, add this to:")
print("~/Library/Application Support/Claude/claude_desktop_config.json")
print("\n{")
print('  "mcpServers": {')
print('    "todoist": {')
print(f'      "command": "{sys.executable}",')
print('      "args": ["-m", "todoist_mcp.server"],')
print('      "env": {')
print(f'        "TODOIST_API_TOKEN": "{api_token}"')
print('      }')
print('    }')
print('  }')
print("}")
print("\nThen restart Claude Desktop and try:")
print('"Show me my Todoist projects"')
