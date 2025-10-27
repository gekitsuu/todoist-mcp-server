#!/usr/bin/env python
"""Test the different Todoist API methods."""

import os
from dotenv import load_dotenv
from todoist_api_python.api import TodoistAPI

load_dotenv()

api_token = os.getenv("TODOIST_API_TOKEN")
api = TodoistAPI(api_token)

print("=" * 60)
print("Testing Todoist API Methods")
print("=" * 60)

# Test 1: get_tasks() with no filters
print("\n1. Testing get_tasks() with no filters:")
tasks = [task for page in api.get_tasks() for task in page]
print(f"   Found {len(tasks)} tasks")

# Test 2: get_tasks() with label filter
print("\n2. Testing get_tasks() with label='reading':")
try:
    tasks = [task for page in api.get_tasks(label='reading') for task in page]
    print(f"   Found {len(tasks)} tasks with 'reading' label")
except Exception as e:
    print(f"   Error: {e}")

# Test 3: filter_tasks() with query="today"
print("\n3. Testing filter_tasks() with query='today':")
try:
    tasks = [task for page in api.filter_tasks(query='today') for task in page]
    print(f"   Found {len(tasks)} tasks for today")
    if tasks:
        print(f"   First task: {tasks[0].content}")
except Exception as e:
    print(f"   Error: {e}")

# Test 4: filter_tasks() with query="overdue"
print("\n4. Testing filter_tasks() with query='overdue':")
try:
    tasks = [task for page in api.filter_tasks(query='overdue') for task in page]
    print(f"   Found {len(tasks)} overdue tasks")
except Exception as e:
    print(f"   Error: {e}")

# Test 5: get_tasks() with project_id
print("\n5. Testing get_tasks() with project_id (Work Kanban):")
try:
    tasks = [task for page in api.get_tasks(project_id='6PH4jvVhh28r26qm') for task in page]
    print(f"   Found {len(tasks)} tasks in Work Kanban project")
except Exception as e:
    print(f"   Error: {e}")

print("\n" + "=" * 60)
print("✅ All API method tests completed!")
print("=" * 60)
