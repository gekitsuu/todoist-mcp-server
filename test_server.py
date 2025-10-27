#!/usr/bin/env python
"""Quick test script to verify Todoist MCP server functionality."""

import os
import sys
from dotenv import load_dotenv
from todoist_api_python.api import TodoistAPI

# Load environment variables
load_dotenv()

def test_connection():
    """Test basic Todoist API connection."""
    print("=" * 60)
    print("Testing Todoist MCP Server Setup")
    print("=" * 60)

    # Check for API token
    api_token = os.getenv("TODOIST_API_TOKEN")
    if not api_token:
        print("❌ ERROR: TODOIST_API_TOKEN not found in .env file")
        sys.exit(1)

    print("✓ API token found in .env file")

    # Test API connection
    try:
        print("\nTesting Todoist API connection...")
        api = TodoistAPI(api_token)

        # Fetch projects
        projects = [proj for page in api.get_projects() for proj in page]
        print(f"✓ Successfully connected to Todoist API")
        print(f"✓ Found {len(projects)} project(s)")

        if projects:
            print("\nYour Projects:")
            for project in projects:
                favorite = " ⭐" if project.is_favorite else ""
                print(f"  - {project.name} (ID: {project.id}){favorite}")

        # Fetch tasks
        print("\nFetching tasks...")
        tasks = [task for page in api.get_tasks() for task in page]
        print(f"✓ Found {len(tasks)} active task(s)")

        if tasks:
            print("\nSample tasks (first 5):")
            for task in tasks[:5]:
                priority_str = f"P{task.priority}" if task.priority > 1 else ""
                due_str = f" - Due: {task.due.date}" if task.due else ""
                print(f"  - [{priority_str}] {task.content}{due_str}")

        # Fetch labels
        print("\nFetching labels...")
        labels = [label for page in api.get_labels() for label in page]
        print(f"✓ Found {len(labels)} label(s)")

        if labels:
            print("\nYour Labels:")
            for label in labels:
                print(f"  - {label.name}")

        print("\n" + "=" * 60)
        print("✅ All tests passed! Your Todoist MCP server is ready.")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Add this server to your Claude Desktop config")
        print("2. Restart Claude Desktop")
        print("3. Try: 'Show me my Todoist projects'")
        print("\nSee README.md for configuration instructions.")

    except Exception as e:
        print(f"\n❌ ERROR: Failed to connect to Todoist API")
        print(f"   Details: {e}")
        print("\nTroubleshooting:")
        print("1. Check that your API token is correct")
        print("2. Visit: https://todoist.com/app/settings/integrations/developer")
        print("3. Generate a new token if needed")
        sys.exit(1)

if __name__ == "__main__":
    test_connection()
