#!/usr/bin/env python
"""Test MCP server tool implementations."""

import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test_mcp_tools():
    """Test the MCP server tool implementations."""
    print("=" * 60)
    print("Testing MCP Server Tools")
    print("=" * 60)

    # Import server components
    from todoist_mcp.server import app, init_todoist_client
    import todoist_mcp.server as server_module

    # Initialize Todoist API client
    print("\nInitializing Todoist API client...")
    api_client = init_todoist_client()
    server_module.todoist_api = api_client
    print("✓ Todoist API client initialized")

    # Test 1: Get all tasks
    print("\n1. Testing todoist_get_tasks with no filters:")
    result = await app.call_tool()("todoist_get_tasks", {})
    print(f"   {result[0].text[:100]}...")

    # Test 2: Get tasks with filter="overdue"
    print("\n2. Testing todoist_get_tasks with filter='overdue':")
    result = await app.call_tool()("todoist_get_tasks", {"filter": "overdue"})
    print(f"   {result[0].text[:100]}...")

    # Test 3: Get tasks with label
    print("\n3. Testing todoist_get_tasks with label='reading':")
    result = await app.call_tool()("todoist_get_tasks", {"label": "reading"})
    print(f"   {result[0].text[:100]}...")

    # Test 4: Get tasks by project
    print("\n4. Testing todoist_get_tasks with project_id:")
    result = await app.call_tool()("todoist_get_tasks", {"project_id": "6PH4jvVhh28r26qm"})
    print(f"   {result[0].text[:100]}...")

    # Test 5: Get projects
    print("\n5. Testing todoist_get_projects:")
    result = await app.call_tool()("todoist_get_projects", {})
    print(f"   {result[0].text[:100]}...")

    # Test 6: Get labels
    print("\n6. Testing todoist_get_labels:")
    result = await app.call_tool()("todoist_get_labels", {})
    print(f"   {result[0].text[:100]}...")

    print("\n" + "=" * 60)
    print("✅ All MCP tool tests passed!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_mcp_tools())
