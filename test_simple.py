#!/usr/bin/env python
"""Simple test to check Todoist API response format."""

import os
from dotenv import load_dotenv
from todoist_api_python.api import TodoistAPI

load_dotenv()

api_token = os.getenv("TODOIST_API_TOKEN")
api = TodoistAPI(api_token)

print("Testing get_projects()...")
projects_result = api.get_projects()
print(f"Type: {type(projects_result)}")
print(f"Result: {projects_result}")

# Try converting to list
projects_list = list(projects_result)
print(f"\nAfter list(): {type(projects_list)}")
print(f"Length: {len(projects_list)}")

if projects_list:
    print(f"\nFirst project type: {type(projects_list[0])}")
    print(f"First project: {projects_list[0]}")
