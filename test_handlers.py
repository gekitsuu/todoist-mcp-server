#!/usr/bin/env python
"""Test MCP server handler functions directly."""

import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test_handlers():
    """Test the handler functions directly."""
    print("=" * 60)
    print("Testing MCP Server Handler Functions")
    print("=" * 60)

    # Import and initialize
    from todoist_mcp.server import (
        init_todoist_client,
        handle_get_tasks,
        handle_get_projects,
        handle_get_labels,
    )
    import todoist_mcp.server as server_module

    print("\nInitializing Todoist API client...")
    api_client = init_todoist_client()
    server_module.todoist_api = api_client
    print("✓ Todoist API client initialized")

    # Test 1: Get all tasks
    print("\n1. Testing handle_get_tasks with no filters:")
    result = await handle_get_tasks({})
    print(f"   {result[0].text[:100]}...")

    # Test 2: Get tasks with filter="overdue"
    print("\n2. Testing handle_get_tasks with filter='overdue':")
    result = await handle_get_tasks({"filter": "overdue"})
    print(f"   {result[0].text[:150]}...")

    # Test 3: Get tasks with filter="today"
    print("\n3. Testing handle_get_tasks with filter='today':")
    result = await handle_get_tasks({"filter": "today"})
    print(f"   {result[0].text[:100]}...")

    # Test 4: Get tasks with label
    print("\n4. Testing handle_get_tasks with label='reading':")
    result = await handle_get_tasks({"label": "reading"})
    print(f"   {result[0].text[:100]}...")

    # Test 5: Get tasks by project
    print("\n5. Testing handle_get_tasks with project_id:")
    result = await handle_get_tasks({"project_id": "6PH4jvVhh28r26qm"})
    print(f"   {result[0].text[:100]}...")

    # Test 6: Get projects
    print("\n6. Testing handle_get_projects:")
    result = await handle_get_projects({})
    print(f"   {result[0].text[:100]}...")

    # Test 7: Get labels
    print("\n7. Testing handle_get_labels:")
    result = await handle_get_labels({})
    print(f"   {result[0].text[:100]}...")

    print("\n" + "=" * 60)
    print("✅ All handler tests passed!")
    print("=" * 60)
    print("\nThe MCP server is ready to use with Claude Desktop!")

if __name__ == "__main__":
    asyncio.run(test_handlers())
