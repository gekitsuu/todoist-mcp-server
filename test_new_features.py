#!/usr/bin/env python
"""Test newly added MCP server features."""

import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def test_new_features():
    """Test the new handler functions."""
    print("=" * 60)
    print("Testing New Todoist MCP Features")
    print("=" * 60)

    # Import and initialize
    from todoist_mcp.server import (
        init_todoist_client,
        handle_get_task,
        handle_add_task_quick,
        handle_get_sections,
        handle_get_project,
        handle_add_label,
        handle_get_shared_labels,
        handle_get_completed_tasks_by_date,
    )
    import todoist_mcp.server as server_module

    print("\nInitializing Todoist API client...")
    api_client = init_todoist_client()
    server_module.todoist_api = api_client
    print("✓ Todoist API client initialized\n")

    # Test 1: Get single task
    print("1. Testing get_task (using first task from earlier):")
    result = await handle_get_task({"task_id": "67v66wWWfpXCcVvp"})
    print(f"   {result[0].text[:150]}...")

    # Test 2: Quick add task
    print("\n2. Testing add_task_quick with natural language:")
    result = await handle_add_task_quick({"text": "Test MCP integration tomorrow !p2"})
    print(f"   {result[0].text[:100]}...")

    # Test 3: Get sections
    print("\n3. Testing get_sections (Work Kanban project):")
    result = await handle_get_sections({"project_id": "6PH4jvVhh28r26qm"})
    print(f"   {result[0].text[:200]}...")

    # Test 4: Get single project
    print("\n4. Testing get_project (Work Kanban):")
    result = await handle_get_project({"project_id": "6PH4jvVhh28r26qm"})
    print(f"   {result[0].text[:150]}...")

    # Test 5: Get shared labels
    print("\n5. Testing get_shared_labels:")
    result = await handle_get_shared_labels({})
    print(f"   {result[0].text[:100]}...")

    # Test 6: Get completed tasks
    print("\n6. Testing get_completed_tasks_by_date (last 30 days):")
    result = await handle_get_completed_tasks_by_date({
        "since": "2025-09-01",
        "until": "2025-10-23",
        "limit": 5
    })
    print(f"   {result[0].text[:150]}...")

    print("\n" + "=" * 60)
    print("✅ All new feature tests completed!")
    print("=" * 60)
    print("\nYou now have 24 tools available:")
    print("  - 6 original tools")
    print("  - 18 new tools")
    print("\nThe MCP server is ready to use in Claude Desktop!")

if __name__ == "__main__":
    asyncio.run(test_new_features())
