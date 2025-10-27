"""Todoist MCP Server implementation."""

import os
import sys
import logging
from datetime import datetime
from typing import Any, Optional

from dotenv import load_dotenv
from todoist_api_python.api import TodoistAPI
from todoist_api_python.models import Task, Project, Label
from mcp.server import Server
from mcp.types import Tool, TextContent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("todoist-mcp")

# Load environment variables
load_dotenv()

# Initialize MCP server
app = Server("todoist-mcp-server")

# Global Todoist API client (initialized in main)
todoist_api: Optional[TodoistAPI] = None


def init_todoist_client() -> TodoistAPI:
    """Initialize and return Todoist API client."""
    api_token = os.getenv("TODOIST_API_TOKEN")

    if not api_token:
        logger.error("TODOIST_API_TOKEN not found in environment variables")
        raise ValueError(
            "TODOIST_API_TOKEN not set. Please set it in your .env file or environment.\n"
            "Get your token from: https://todoist.com/app/settings/integrations/developer"
        )

    try:
        client = TodoistAPI(api_token)
        # Test the connection by iterating the paginator
        [_ for _ in client.get_projects()]
        logger.info("Successfully connected to Todoist API")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize Todoist API: {e}")
        raise ValueError(f"Failed to connect to Todoist API: {e}")


def format_task(task: Task) -> str:
    """Format a task object into a readable string."""
    lines = [
        f"ID: {task.id}",
        f"Content: {task.content}",
        f"Priority: {task.priority} (4=urgent, 1=normal)",
    ]

    if task.description:
        lines.append(f"Description: {task.description}")

    if task.due:
        lines.append(f"Due: {task.due.date if task.due.date else 'Not set'}")

    if task.labels:
        lines.append(f"Labels: {', '.join(task.labels)}")

    if task.project_id:
        lines.append(f"Project ID: {task.project_id}")

    lines.append(f"URL: {task.url}")

    return "\n".join(lines)


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available Todoist tools."""
    return [
        Tool(
            name="todoist_get_tasks",
            description=(
                "Fetch tasks from Todoist with optional filters. "
                "Returns tasks with their IDs, content, priority, due dates, labels, and URLs."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "Filter tasks by project ID",
                    },
                    "label": {
                        "type": "string",
                        "description": "Filter tasks by label name",
                    },
                    "filter": {
                        "type": "string",
                        "description": (
                            "Todoist filter query (e.g., 'today', 'overdue', 'priority 1'). "
                            "See https://todoist.com/help/articles/205248842"
                        ),
                    },
                },
            },
        ),
        Tool(
            name="todoist_create_task",
            description="Create a new task in Todoist with optional project, priority, due date, and labels.",
            inputSchema={
                "type": "object",
                "properties": {
                    "content": {
                        "type": "string",
                        "description": "The task content/title (required)",
                    },
                    "description": {
                        "type": "string",
                        "description": "Additional task description",
                    },
                    "project_id": {
                        "type": "string",
                        "description": "Project ID to add the task to",
                    },
                    "priority": {
                        "type": "integer",
                        "description": "Priority from 1 (normal) to 4 (urgent)",
                        "minimum": 1,
                        "maximum": 4,
                    },
                    "due_string": {
                        "type": "string",
                        "description": (
                            "Human-readable due date (e.g., 'today', 'tomorrow', 'next Monday', "
                            "'Jan 23'). Todoist will parse this naturally."
                        ),
                    },
                    "labels": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of label names to add to the task",
                    },
                },
                "required": ["content"],
            },
        ),
        Tool(
            name="todoist_update_task",
            description=(
                "Update an existing task. Can change content, description, priority, "
                "due date, or move to a different project."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": "The ID of the task to update (required)",
                    },
                    "content": {
                        "type": "string",
                        "description": "New task content/title",
                    },
                    "description": {
                        "type": "string",
                        "description": "New task description",
                    },
                    "priority": {
                        "type": "integer",
                        "description": "New priority from 1 (normal) to 4 (urgent)",
                        "minimum": 1,
                        "maximum": 4,
                    },
                    "due_string": {
                        "type": "string",
                        "description": (
                            "New due date in human-readable format (e.g., 'tomorrow', "
                            "'next week', 'no date' to remove due date)"
                        ),
                    },
                    "labels": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "New list of label names (replaces existing labels)",
                    },
                },
                "required": ["task_id"],
            },
        ),
        Tool(
            name="todoist_complete_task",
            description="Mark a task as complete in Todoist.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": "The ID of the task to complete (required)",
                    },
                },
                "required": ["task_id"],
            },
        ),
        Tool(
            name="todoist_get_projects",
            description="List all projects in Todoist with their IDs and names.",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        Tool(
            name="todoist_get_labels",
            description="List all labels in Todoist with their IDs and names.",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        # Additional Task Operations
        Tool(
            name="todoist_get_task",
            description="Get a single task by its ID with full details.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": "The ID of the task to retrieve (required)",
                    },
                },
                "required": ["task_id"],
            },
        ),
        Tool(
            name="todoist_move_task",
            description="Move a task to a different project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": "The ID of the task to move (required)",
                    },
                    "project_id": {
                        "type": "string",
                        "description": "The ID of the project to move the task to (required)",
                    },
                },
                "required": ["task_id", "project_id"],
            },
        ),
        Tool(
            name="todoist_add_task_quick",
            description=(
                "Quick add a task using Todoist's natural language processing. "
                "Supports natural language for dates, priorities, projects, and labels. "
                "Example: 'Buy milk tomorrow @home !p1' or 'Meeting with John next Monday at 2pm #Work'"
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": (
                            "Task text with natural language parsing (required). "
                            "Can include dates, priorities (!p1-!p4), projects (#ProjectName), "
                            "and labels (@label)"
                        ),
                    },
                },
                "required": ["text"],
            },
        ),
        Tool(
            name="todoist_get_completed_tasks_by_date",
            description="Get tasks completed within a specific date range.",
            inputSchema={
                "type": "object",
                "properties": {
                    "since": {
                        "type": "string",
                        "description": (
                            "Start date in YYYY-MM-DD format (e.g., '2025-01-01'). "
                            "Required."
                        ),
                    },
                    "until": {
                        "type": "string",
                        "description": (
                            "End date in YYYY-MM-DD format (e.g., '2025-01-31'). "
                            "Optional, defaults to today."
                        ),
                    },
                    "project_id": {
                        "type": "string",
                        "description": "Filter by project ID (optional)",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of tasks to return (1-200, default 100)",
                        "minimum": 1,
                        "maximum": 200,
                    },
                },
                "required": ["since"],
            },
        ),
        # Comment Operations
        Tool(
            name="todoist_add_comment",
            description="Add a comment to a task or project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": "ID of the task to comment on (use either task_id or project_id)",
                    },
                    "project_id": {
                        "type": "string",
                        "description": "ID of the project to comment on (use either task_id or project_id)",
                    },
                    "content": {
                        "type": "string",
                        "description": "The comment text (required)",
                    },
                },
                "required": ["content"],
            },
        ),
        Tool(
            name="todoist_get_comments",
            description="Get all comments for a task or project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task_id": {
                        "type": "string",
                        "description": "ID of the task (use either task_id or project_id)",
                    },
                    "project_id": {
                        "type": "string",
                        "description": "ID of the project (use either task_id or project_id)",
                    },
                },
            },
        ),
        Tool(
            name="todoist_update_comment",
            description="Update an existing comment.",
            inputSchema={
                "type": "object",
                "properties": {
                    "comment_id": {
                        "type": "string",
                        "description": "The ID of the comment to update (required)",
                    },
                    "content": {
                        "type": "string",
                        "description": "The new comment text (required)",
                    },
                },
                "required": ["comment_id", "content"],
            },
        ),
        # Section Operations
        Tool(
            name="todoist_get_sections",
            description="List all sections in a project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The ID of the project (optional, if omitted returns all sections)",
                    },
                },
            },
        ),
        Tool(
            name="todoist_add_section",
            description="Create a new section in a project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "The name of the section (required)",
                    },
                    "project_id": {
                        "type": "string",
                        "description": "The ID of the project (required)",
                    },
                },
                "required": ["name", "project_id"],
            },
        ),
        Tool(
            name="todoist_update_section",
            description="Update an existing section's name.",
            inputSchema={
                "type": "object",
                "properties": {
                    "section_id": {
                        "type": "string",
                        "description": "The ID of the section to update (required)",
                    },
                    "name": {
                        "type": "string",
                        "description": "The new name for the section (required)",
                    },
                },
                "required": ["section_id", "name"],
            },
        ),
        # Project Operations
        Tool(
            name="todoist_get_project",
            description="Get details of a specific project by ID.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The ID of the project (required)",
                    },
                },
                "required": ["project_id"],
            },
        ),
        Tool(
            name="todoist_add_project",
            description="Create a new project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "The name of the project (required)",
                    },
                    "color": {
                        "type": "string",
                        "description": (
                            "Color name (e.g., 'green', 'red', 'blue', 'yellow', 'orange', "
                            "'purple', 'pink', 'grey', 'brown', 'sky_blue', 'mint_green')"
                        ),
                    },
                    "is_favorite": {
                        "type": "boolean",
                        "description": "Whether the project is a favorite",
                    },
                },
                "required": ["name"],
            },
        ),
        Tool(
            name="todoist_update_project",
            description="Update an existing project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The ID of the project to update (required)",
                    },
                    "name": {
                        "type": "string",
                        "description": "New name for the project",
                    },
                    "color": {
                        "type": "string",
                        "description": "New color for the project",
                    },
                    "is_favorite": {
                        "type": "boolean",
                        "description": "Whether the project is a favorite",
                    },
                },
                "required": ["project_id"],
            },
        ),
        Tool(
            name="todoist_archive_project",
            description="Archive a project (hides it from active view but preserves it).",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The ID of the project to archive (required)",
                    },
                },
                "required": ["project_id"],
            },
        ),
        Tool(
            name="todoist_unarchive_project",
            description="Unarchive a previously archived project.",
            inputSchema={
                "type": "object",
                "properties": {
                    "project_id": {
                        "type": "string",
                        "description": "The ID of the project to unarchive (required)",
                    },
                },
                "required": ["project_id"],
            },
        ),
        # Label Operations
        Tool(
            name="todoist_add_label",
            description="Create a new label.",
            inputSchema={
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "The name of the label (required)",
                    },
                    "color": {
                        "type": "string",
                        "description": "Color name for the label",
                    },
                },
                "required": ["name"],
            },
        ),
        Tool(
            name="todoist_update_label",
            description="Update an existing label.",
            inputSchema={
                "type": "object",
                "properties": {
                    "label_id": {
                        "type": "string",
                        "description": "The ID of the label to update (required)",
                    },
                    "name": {
                        "type": "string",
                        "description": "New name for the label",
                    },
                    "color": {
                        "type": "string",
                        "description": "New color for the label",
                    },
                },
                "required": ["label_id"],
            },
        ),
        Tool(
            name="todoist_get_shared_labels",
            description="Get all shared labels (labels used in shared projects).",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls for Todoist operations."""
    if not todoist_api:
        return [TextContent(type="text", text="Error: Todoist API not initialized")]

    try:
        # Task operations
        if name == "todoist_get_tasks":
            return await handle_get_tasks(arguments)
        elif name == "todoist_create_task":
            return await handle_create_task(arguments)
        elif name == "todoist_update_task":
            return await handle_update_task(arguments)
        elif name == "todoist_complete_task":
            return await handle_complete_task(arguments)
        elif name == "todoist_get_task":
            return await handle_get_task(arguments)
        elif name == "todoist_move_task":
            return await handle_move_task(arguments)
        elif name == "todoist_add_task_quick":
            return await handle_add_task_quick(arguments)
        elif name == "todoist_get_completed_tasks_by_date":
            return await handle_get_completed_tasks_by_date(arguments)
        # Project operations
        elif name == "todoist_get_projects":
            return await handle_get_projects(arguments)
        elif name == "todoist_get_project":
            return await handle_get_project(arguments)
        elif name == "todoist_add_project":
            return await handle_add_project(arguments)
        elif name == "todoist_update_project":
            return await handle_update_project(arguments)
        elif name == "todoist_archive_project":
            return await handle_archive_project(arguments)
        elif name == "todoist_unarchive_project":
            return await handle_unarchive_project(arguments)
        # Label operations
        elif name == "todoist_get_labels":
            return await handle_get_labels(arguments)
        elif name == "todoist_add_label":
            return await handle_add_label(arguments)
        elif name == "todoist_update_label":
            return await handle_update_label(arguments)
        elif name == "todoist_get_shared_labels":
            return await handle_get_shared_labels(arguments)
        # Comment operations
        elif name == "todoist_add_comment":
            return await handle_add_comment(arguments)
        elif name == "todoist_get_comments":
            return await handle_get_comments(arguments)
        elif name == "todoist_update_comment":
            return await handle_update_comment(arguments)
        # Section operations
        elif name == "todoist_get_sections":
            return await handle_get_sections(arguments)
        elif name == "todoist_add_section":
            return await handle_add_section(arguments)
        elif name == "todoist_update_section":
            return await handle_update_section(arguments)
        else:
            return [TextContent(type="text", text=f"Error: Unknown tool '{name}'")]

    except Exception as e:
        logger.error(f"Error in {name}: {e}")
        return [TextContent(type="text", text=f"Error: {str(e)}")]


async def handle_get_tasks(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_tasks tool call."""
    project_id = arguments.get("project_id")
    label = arguments.get("label")
    filter_query = arguments.get("filter")

    try:
        # Use filter_tasks() if filter is provided, otherwise use get_tasks()
        if filter_query:
            # Use filter_tasks for filter queries like "today", "overdue", etc.
            tasks = [task for page in todoist_api.filter_tasks(query=filter_query) for task in page]
        else:
            # Use get_tasks for project_id and label filtering
            tasks = [task for page in todoist_api.get_tasks(
                project_id=project_id,
                label=label,
            ) for task in page]

        if not tasks:
            return [TextContent(type="text", text="No tasks found matching the criteria.")]

        result = [f"Found {len(tasks)} task(s):\n"]
        for i, task in enumerate(tasks, 1):
            result.append(f"\n--- Task {i} ---")
            result.append(format_task(task))

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching tasks: {e}")
        return [TextContent(type="text", text=f"Failed to fetch tasks: {str(e)}")]


async def handle_create_task(arguments: dict) -> list[TextContent]:
    """Handle todoist_create_task tool call."""
    content = arguments.get("content")

    if not content:
        return [TextContent(type="text", text="Error: 'content' is required to create a task")]

    try:
        task = todoist_api.add_task(
            content=content,
            description=arguments.get("description"),
            project_id=arguments.get("project_id"),
            priority=arguments.get("priority"),
            due_string=arguments.get("due_string"),
            labels=arguments.get("labels"),
        )

        result = ["Task created successfully!\n", format_task(task)]
        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error creating task: {e}")
        return [TextContent(type="text", text=f"Failed to create task: {str(e)}")]


async def handle_update_task(arguments: dict) -> list[TextContent]:
    """Handle todoist_update_task tool call."""
    task_id = arguments.get("task_id")

    if not task_id:
        return [TextContent(type="text", text="Error: 'task_id' is required to update a task")]

    # Build update parameters (only include non-None values)
    update_params = {}
    if arguments.get("content"):
        update_params["content"] = arguments["content"]
    if arguments.get("description") is not None:
        update_params["description"] = arguments["description"]
    if arguments.get("priority"):
        update_params["priority"] = arguments["priority"]
    if arguments.get("due_string"):
        update_params["due_string"] = arguments["due_string"]
    if arguments.get("labels") is not None:
        update_params["labels"] = arguments["labels"]

    if not update_params:
        return [TextContent(
            type="text",
            text="Error: No update parameters provided. Specify at least one field to update."
        )]

    try:
        task = todoist_api.update_task(task_id=task_id, **update_params)
        result = ["Task updated successfully!\n", format_task(task)]
        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error updating task: {e}")
        return [TextContent(type="text", text=f"Failed to update task: {str(e)}")]


async def handle_complete_task(arguments: dict) -> list[TextContent]:
    """Handle todoist_complete_task tool call."""
    task_id = arguments.get("task_id")

    if not task_id:
        return [TextContent(type="text", text="Error: 'task_id' is required to complete a task")]

    try:
        todoist_api.complete_task(task_id=task_id)
        return [TextContent(type="text", text=f"Task {task_id} marked as complete!")]

    except Exception as e:
        logger.error(f"Error completing task: {e}")
        return [TextContent(type="text", text=f"Failed to complete task: {str(e)}")]


async def handle_get_projects(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_projects tool call."""
    try:
        # Get all projects from paginator
        projects = [proj for page in todoist_api.get_projects() for proj in page]

        if not projects:
            return [TextContent(type="text", text="No projects found.")]

        result = [f"Found {len(projects)} project(s):\n"]
        for project in projects:
            result.append(f"- {project.name} (ID: {project.id})")
            if project.is_favorite:
                result[-1] += " [Favorite]"

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching projects: {e}")
        return [TextContent(type="text", text=f"Failed to fetch projects: {str(e)}")]


async def handle_get_labels(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_labels tool call."""
    try:
        # Get all labels from paginator
        labels = [label for page in todoist_api.get_labels() for label in page]

        if not labels:
            return [TextContent(type="text", text="No labels found.")]

        result = [f"Found {len(labels)} label(s):\n"]
        for label in labels:
            result.append(f"- {label.name} (ID: {label.id})")

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching labels: {e}")
        return [TextContent(type="text", text=f"Failed to fetch labels: {str(e)}")]


# ============================================================================
# Additional Task Handlers
# ============================================================================

async def handle_get_task(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_task tool call."""
    task_id = arguments.get("task_id")

    if not task_id:
        return [TextContent(type="text", text="Error: 'task_id' is required")]

    try:
        task = todoist_api.get_task(task_id=task_id)
        result = ["Task details:\n", format_task(task)]
        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching task: {e}")
        return [TextContent(type="text", text=f"Failed to fetch task: {str(e)}")]


async def handle_move_task(arguments: dict) -> list[TextContent]:
    """Handle todoist_move_task tool call."""
    task_id = arguments.get("task_id")
    project_id = arguments.get("project_id")

    if not task_id or not project_id:
        return [TextContent(type="text", text="Error: Both 'task_id' and 'project_id' are required")]

    try:
        todoist_api.move_task(task_id=task_id, project_id=project_id)
        return [TextContent(type="text", text=f"Task {task_id} moved to project {project_id}")]

    except Exception as e:
        logger.error(f"Error moving task: {e}")
        return [TextContent(type="text", text=f"Failed to move task: {str(e)}")]


async def handle_add_task_quick(arguments: dict) -> list[TextContent]:
    """Handle todoist_add_task_quick tool call."""
    text = arguments.get("text")

    if not text:
        return [TextContent(type="text", text="Error: 'text' is required")]

    try:
        task = todoist_api.add_task_quick(text=text)
        result = ["Task created with quick add!\n", format_task(task)]
        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error quick adding task: {e}")
        return [TextContent(type="text", text=f"Failed to quick add task: {str(e)}")]


async def handle_get_completed_tasks_by_date(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_completed_tasks_by_date tool call."""
    since = arguments.get("since")
    until = arguments.get("until")
    project_id = arguments.get("project_id")
    limit = arguments.get("limit")

    if not since:
        return [TextContent(type="text", text="Error: 'since' date is required (format: YYYY-MM-DD)")]

    try:
        # Convert string dates to datetime objects
        from datetime import datetime
        since_dt = datetime.fromisoformat(since)
        until_dt = datetime.fromisoformat(until) if until else datetime.now()

        # Note: API doesn't support project_id, but we can filter results
        # Use get_completed_tasks_by_completion_date
        tasks = [task for page in todoist_api.get_completed_tasks_by_completion_date(
            since=since_dt,
            until=until_dt,
            limit=limit
        ) for task in page]

        # Filter by project_id if specified
        if project_id and tasks:
            tasks = [t for t in tasks if t.project_id == project_id]

        if not tasks:
            msg = f"No completed tasks found since {since}"
            if project_id:
                msg += f" in project {project_id}"
            return [TextContent(type="text", text=msg + ".")]

        result = [f"Found {len(tasks)} completed task(s) since {since}:\n"]
        for i, task in enumerate(tasks, 1):
            result.append(f"\n--- Task {i} ---")
            result.append(format_task(task))

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching completed tasks: {e}")
        return [TextContent(type="text", text=f"Failed to fetch completed tasks: {str(e)}")]


# ============================================================================
# Comment Handlers
# ============================================================================

async def handle_add_comment(arguments: dict) -> list[TextContent]:
    """Handle todoist_add_comment tool call."""
    task_id = arguments.get("task_id")
    project_id = arguments.get("project_id")
    content = arguments.get("content")

    if not content:
        return [TextContent(type="text", text="Error: 'content' is required")]

    if not task_id and not project_id:
        return [TextContent(type="text", text="Error: Either 'task_id' or 'project_id' is required")]

    try:
        comment = todoist_api.add_comment(
            task_id=task_id,
            project_id=project_id,
            content=content
        )
        target = f"task {task_id}" if task_id else f"project {project_id}"
        return [TextContent(type="text", text=f"Comment added to {target}!\nComment ID: {comment.id}")]

    except Exception as e:
        logger.error(f"Error adding comment: {e}")
        return [TextContent(type="text", text=f"Failed to add comment: {str(e)}")]


async def handle_get_comments(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_comments tool call."""
    task_id = arguments.get("task_id")
    project_id = arguments.get("project_id")

    if not task_id and not project_id:
        return [TextContent(type="text", text="Error: Either 'task_id' or 'project_id' is required")]

    try:
        comments = [c for page in todoist_api.get_comments(
            task_id=task_id,
            project_id=project_id
        ) for c in page]

        if not comments:
            target = f"task {task_id}" if task_id else f"project {project_id}"
            return [TextContent(type="text", text=f"No comments found for {target}.")]

        target = f"task {task_id}" if task_id else f"project {project_id}"
        result = [f"Found {len(comments)} comment(s) on {target}:\n"]
        for i, comment in enumerate(comments, 1):
            result.append(f"\n--- Comment {i} ---")
            result.append(f"ID: {comment.id}")
            result.append(f"Content: {comment.content}")
            result.append(f"Posted at: {comment.posted_at}")

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching comments: {e}")
        return [TextContent(type="text", text=f"Failed to fetch comments: {str(e)}")]


async def handle_update_comment(arguments: dict) -> list[TextContent]:
    """Handle todoist_update_comment tool call."""
    comment_id = arguments.get("comment_id")
    content = arguments.get("content")

    if not comment_id or not content:
        return [TextContent(type="text", text="Error: Both 'comment_id' and 'content' are required")]

    try:
        comment = todoist_api.update_comment(comment_id=comment_id, content=content)
        return [TextContent(type="text", text=f"Comment {comment_id} updated successfully!")]

    except Exception as e:
        logger.error(f"Error updating comment: {e}")
        return [TextContent(type="text", text=f"Failed to update comment: {str(e)}")]


# ============================================================================
# Section Handlers
# ============================================================================

async def handle_get_sections(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_sections tool call."""
    project_id = arguments.get("project_id")

    try:
        sections = [s for page in todoist_api.get_sections(project_id=project_id) for s in page]

        if not sections:
            target = f"in project {project_id}" if project_id else "across all projects"
            return [TextContent(type="text", text=f"No sections found {target}.")]

        target = f"in project {project_id}" if project_id else "across all projects"
        result = [f"Found {len(sections)} section(s) {target}:\n"]
        for section in sections:
            result.append(f"- {section.name} (ID: {section.id}, Project ID: {section.project_id})")

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching sections: {e}")
        return [TextContent(type="text", text=f"Failed to fetch sections: {str(e)}")]


async def handle_add_section(arguments: dict) -> list[TextContent]:
    """Handle todoist_add_section tool call."""
    name = arguments.get("name")
    project_id = arguments.get("project_id")

    if not name or not project_id:
        return [TextContent(type="text", text="Error: Both 'name' and 'project_id' are required")]

    try:
        section = todoist_api.add_section(name=name, project_id=project_id)
        return [TextContent(
            type="text",
            text=f"Section '{section.name}' created!\nSection ID: {section.id}"
        )]

    except Exception as e:
        logger.error(f"Error creating section: {e}")
        return [TextContent(type="text", text=f"Failed to create section: {str(e)}")]


async def handle_update_section(arguments: dict) -> list[TextContent]:
    """Handle todoist_update_section tool call."""
    section_id = arguments.get("section_id")
    name = arguments.get("name")

    if not section_id or not name:
        return [TextContent(type="text", text="Error: Both 'section_id' and 'name' are required")]

    try:
        section = todoist_api.update_section(section_id=section_id, name=name)
        return [TextContent(type="text", text=f"Section {section_id} renamed to '{name}'")]

    except Exception as e:
        logger.error(f"Error updating section: {e}")
        return [TextContent(type="text", text=f"Failed to update section: {str(e)}")]


# ============================================================================
# Project Handlers
# ============================================================================

async def handle_get_project(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_project tool call."""
    project_id = arguments.get("project_id")

    if not project_id:
        return [TextContent(type="text", text="Error: 'project_id' is required")]

    try:
        project = todoist_api.get_project(project_id=project_id)

        result = [
            f"Project: {project.name}",
            f"ID: {project.id}",
            f"Color: {project.color}",
            f"Is Favorite: {'Yes' if project.is_favorite else 'No'}",
            f"Is Shared: {'Yes' if project.is_shared else 'No'}",
            f"View Style: {project.view_style}",
            f"Created: {project.created_at}",
        ]

        if project.parent_id:
            result.append(f"Parent Project ID: {project.parent_id}")

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching project: {e}")
        return [TextContent(type="text", text=f"Failed to fetch project: {str(e)}")]


async def handle_add_project(arguments: dict) -> list[TextContent]:
    """Handle todoist_add_project tool call."""
    name = arguments.get("name")
    color = arguments.get("color")
    is_favorite = arguments.get("is_favorite")

    if not name:
        return [TextContent(type="text", text="Error: 'name' is required")]

    try:
        project = todoist_api.add_project(
            name=name,
            color=color,
            is_favorite=is_favorite
        )
        return [TextContent(
            type="text",
            text=f"Project '{project.name}' created!\nProject ID: {project.id}"
        )]

    except Exception as e:
        logger.error(f"Error creating project: {e}")
        return [TextContent(type="text", text=f"Failed to create project: {str(e)}")]


async def handle_update_project(arguments: dict) -> list[TextContent]:
    """Handle todoist_update_project tool call."""
    project_id = arguments.get("project_id")

    if not project_id:
        return [TextContent(type="text", text="Error: 'project_id' is required")]

    # Build update parameters
    update_params = {}
    if arguments.get("name"):
        update_params["name"] = arguments["name"]
    if arguments.get("color"):
        update_params["color"] = arguments["color"]
    if arguments.get("is_favorite") is not None:
        update_params["is_favorite"] = arguments["is_favorite"]

    if not update_params:
        return [TextContent(
            type="text",
            text="Error: At least one parameter to update must be provided (name, color, or is_favorite)"
        )]

    try:
        project = todoist_api.update_project(project_id=project_id, **update_params)
        return [TextContent(type="text", text=f"Project '{project.name}' updated successfully!")]

    except Exception as e:
        logger.error(f"Error updating project: {e}")
        return [TextContent(type="text", text=f"Failed to update project: {str(e)}")]


async def handle_archive_project(arguments: dict) -> list[TextContent]:
    """Handle todoist_archive_project tool call."""
    project_id = arguments.get("project_id")

    if not project_id:
        return [TextContent(type="text", text="Error: 'project_id' is required")]

    try:
        todoist_api.archive_project(project_id=project_id)
        return [TextContent(type="text", text=f"Project {project_id} archived successfully!")]

    except Exception as e:
        logger.error(f"Error archiving project: {e}")
        return [TextContent(type="text", text=f"Failed to archive project: {str(e)}")]


async def handle_unarchive_project(arguments: dict) -> list[TextContent]:
    """Handle todoist_unarchive_project tool call."""
    project_id = arguments.get("project_id")

    if not project_id:
        return [TextContent(type="text", text="Error: 'project_id' is required")]

    try:
        todoist_api.unarchive_project(project_id=project_id)
        return [TextContent(type="text", text=f"Project {project_id} unarchived successfully!")]

    except Exception as e:
        logger.error(f"Error unarchiving project: {e}")
        return [TextContent(type="text", text=f"Failed to unarchive project: {str(e)}")]


# ============================================================================
# Label Handlers
# ============================================================================

async def handle_add_label(arguments: dict) -> list[TextContent]:
    """Handle todoist_add_label tool call."""
    name = arguments.get("name")
    color = arguments.get("color")

    if not name:
        return [TextContent(type="text", text="Error: 'name' is required")]

    try:
        label = todoist_api.add_label(name=name, color=color)
        return [TextContent(
            type="text",
            text=f"Label '{label.name}' created!\nLabel ID: {label.id}"
        )]

    except Exception as e:
        logger.error(f"Error creating label: {e}")
        return [TextContent(type="text", text=f"Failed to create label: {str(e)}")]


async def handle_update_label(arguments: dict) -> list[TextContent]:
    """Handle todoist_update_label tool call."""
    label_id = arguments.get("label_id")

    if not label_id:
        return [TextContent(type="text", text="Error: 'label_id' is required")]

    # Build update parameters
    update_params = {}
    if arguments.get("name"):
        update_params["name"] = arguments["name"]
    if arguments.get("color"):
        update_params["color"] = arguments["color"]

    if not update_params:
        return [TextContent(
            type="text",
            text="Error: At least one parameter to update must be provided (name or color)"
        )]

    try:
        label = todoist_api.update_label(label_id=label_id, **update_params)
        return [TextContent(type="text", text=f"Label '{label.name}' updated successfully!")]

    except Exception as e:
        logger.error(f"Error updating label: {e}")
        return [TextContent(type="text", text=f"Failed to update label: {str(e)}")]


async def handle_get_shared_labels(arguments: dict) -> list[TextContent]:
    """Handle todoist_get_shared_labels tool call."""
    try:
        # Note: get_shared_labels returns strings, not label objects
        label_names = [label for page in todoist_api.get_shared_labels() for label in page]

        if not label_names:
            return [TextContent(type="text", text="No shared labels found.")]

        result = [f"Found {len(label_names)} shared label(s):\n"]
        for label_name in label_names:
            result.append(f"- {label_name}")

        return [TextContent(type="text", text="\n".join(result))]

    except Exception as e:
        logger.error(f"Error fetching shared labels: {e}")
        return [TextContent(type="text", text=f"Failed to fetch shared labels: {str(e)}")]


async def main():
    """Main entry point for the MCP server."""
    global todoist_api

    try:
        # Initialize Todoist client
        todoist_api = init_todoist_client()

        # Import required for server running
        from mcp.server.stdio import stdio_server

        # Run the server
        logger.info("Starting Todoist MCP server...")
        async with stdio_server() as (read_stream, write_stream):
            await app.run(
                read_stream,
                write_stream,
                app.create_initialization_options()
            )

    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Failed to start server: {e}")
        sys.exit(1)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
