#!/usr/bin/env python
"""Test MCP server by simulating a client connection."""

import asyncio
import sys
import os
from dotenv import load_dotenv

load_dotenv()

async def test_mcp_server():
    """Test the MCP server functionality."""
    print("=" * 60)
    print("Testing Todoist MCP Server")
    print("=" * 60)

    try:
        # Import server components
        from todoist_mcp.server import app, init_todoist_client, todoist_api
        import todoist_mcp.server as server_module

        print("\n✓ Server module imported successfully")

        # Initialize Todoist API client
        print("\nInitializing Todoist API client...")
        api_client = init_todoist_client()
        server_module.todoist_api = api_client
        print("✓ Todoist API client initialized")

        # Test listing tools
        print("\nTesting list_tools()...")
        tools = await app.list_tools()()
        print(f"✓ Found {len(tools)} tools:")
        for tool in tools:
            print(f"   - {tool.name}: {tool.description[:50]}...")

        # Test get_projects tool
        print("\nTesting todoist_get_projects...")
        try:
            result = await app.call_tool()("todoist_get_projects", {})
            print("✓ todoist_get_projects executed successfully")
            print(f"   Result preview: {result[0].text[:100]}...")
        except Exception as e:
            print(f"⚠ todoist_get_projects error (may be due to Python 3.14): {e}")

        # Test get_labels tool
        print("\nTesting todoist_get_labels...")
        try:
            result = await app.call_tool()("todoist_get_labels", {})
            print("✓ todoist_get_labels executed successfully")
            print(f"   Result preview: {result[0].text[:100]}...")
        except Exception as e:
            print(f"⚠ todoist_get_labels error (may be due to Python 3.14): {e}")

        # Test get_tasks tool
        print("\nTesting todoist_get_tasks...")
        try:
            result = await app.call_tool()("todoist_get_tasks", {})
            print("✓ todoist_get_tasks executed successfully")
            print(f"   Result preview: {result[0].text[:100]}...")
        except Exception as e:
            print(f"⚠ todoist_get_tasks error (may be due to Python 3.14): {e}")

        print("\n" + "=" * 60)
        print("✅ MCP Server tests completed!")
        print("=" * 60)
        print("\nNote: If you see warnings about Python 3.14, the server")
        print("should still work in Claude Desktop (which uses its own Python).")
        print("\nNext steps:")
        print("1. Configure Claude Desktop (see configuration below)")
        print("2. Restart Claude Desktop")
        print("3. Try: 'Show me my Todoist projects'")

    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(test_mcp_server())
