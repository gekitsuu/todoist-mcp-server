"""Test MCP handler functions."""

import pytest
from unittest.mock import Mock, AsyncMock, patch, MagicMock
from todoist_mcp.server import (
    handle_complete_task,
    handle_get_tasks,
    handle_create_task,
    handle_update_task,
    handle_get_task,
    handle_move_task,
    handle_add_task_quick,
    handle_get_projects,
    handle_get_project,
    handle_add_project,
    handle_get_labels,
    handle_add_label,
)
import todoist_mcp.server as server_module


@pytest.fixture
def mock_todoist_api():
    """Mock Todoist API client."""
    mock_api = Mock()
    server_module.todoist_api = mock_api
    return mock_api


@pytest.fixture
def mock_task():
    """Mock Todoist task."""
    task = Mock()
    task.id = "test_task_123"
    task.content = "Test Task"
    task.description = "Test Description"
    task.priority = 3
    task.due = None
    task.labels = ["test"]
    task.project_id = "project_123"
    task.url = "https://todoist.com/test"
    return task


@pytest.fixture
def mock_project():
    """Mock Todoist project."""
    project = Mock()
    project.id = "project_123"
    project.name = "Test Project"
    project.color = "blue"
    project.is_favorite = False
    project.is_shared = False
    project.view_style = "list"
    project.created_at = "2025-01-01"
    project.parent_id = None
    return project


@pytest.mark.asyncio
async def test_complete_task_calls_correct_method(mock_todoist_api):
    """Test that complete_task calls the correct API method."""
    # This test would have caught the close_task vs complete_task bug
    mock_todoist_api.complete_task = Mock(return_value=True)

    result = await handle_complete_task({"task_id": "test_123"})

    # Verify the correct method was called
    mock_todoist_api.complete_task.assert_called_once_with(task_id="test_123")
    assert "marked as complete" in result[0].text

    # Ensure close_task was NOT called (this would fail with the bug)
    assert not hasattr(mock_todoist_api, 'close_task') or not mock_todoist_api.close_task.called


@pytest.mark.asyncio
async def test_complete_task_missing_task_id(mock_todoist_api):
    """Test complete_task with missing task_id."""
    result = await handle_complete_task({})

    assert "Error" in result[0].text
    assert "task_id" in result[0].text


@pytest.mark.asyncio
async def test_get_task_calls_correct_method(mock_todoist_api, mock_task):
    """Test that get_task calls the correct API method."""
    mock_todoist_api.get_task = Mock(return_value=mock_task)

    result = await handle_get_task({"task_id": "test_123"})

    mock_todoist_api.get_task.assert_called_once_with(task_id="test_123")
    assert "Test Task" in result[0].text


@pytest.mark.asyncio
async def test_move_task_calls_correct_method(mock_todoist_api):
    """Test that move_task calls the correct API method."""
    mock_todoist_api.move_task = Mock()

    result = await handle_move_task({
        "task_id": "task_123",
        "project_id": "project_456"
    })

    mock_todoist_api.move_task.assert_called_once_with(
        task_id="task_123",
        project_id="project_456"
    )
    assert "moved" in result[0].text.lower()


@pytest.mark.asyncio
async def test_add_task_quick_calls_correct_method(mock_todoist_api, mock_task):
    """Test that add_task_quick calls the correct API method."""
    mock_todoist_api.add_task_quick = Mock(return_value=mock_task)

    result = await handle_add_task_quick({"text": "Buy milk tomorrow !p2"})

    mock_todoist_api.add_task_quick.assert_called_once_with(text="Buy milk tomorrow !p2")
    assert "Test Task" in result[0].text


@pytest.mark.asyncio
async def test_get_tasks_with_filter_uses_filter_tasks(mock_todoist_api, mock_task):
    """Test that get_tasks with filter parameter uses filter_tasks API method."""
    # Mock the paginator
    mock_todoist_api.filter_tasks = Mock(return_value=[[mock_task]])

    result = await handle_get_tasks({"filter": "today"})

    # Should call filter_tasks, not get_tasks
    mock_todoist_api.filter_tasks.assert_called_once_with(query="today")
    assert "Test Task" in result[0].text


@pytest.mark.asyncio
async def test_get_tasks_with_project_uses_get_tasks(mock_todoist_api, mock_task):
    """Test that get_tasks with project_id uses get_tasks API method."""
    # Mock the paginator
    mock_todoist_api.get_tasks = Mock(return_value=[[mock_task]])

    result = await handle_get_tasks({"project_id": "project_123"})

    # Should call get_tasks with project_id
    mock_todoist_api.get_tasks.assert_called_once_with(
        project_id="project_123",
        label=None
    )
    assert "Test Task" in result[0].text


@pytest.mark.asyncio
async def test_create_task_calls_add_task(mock_todoist_api, mock_task):
    """Test that create_task calls add_task API method."""
    mock_todoist_api.add_task = Mock(return_value=mock_task)

    result = await handle_create_task({
        "content": "New Task",
        "priority": 3
    })

    mock_todoist_api.add_task.assert_called_once()
    call_kwargs = mock_todoist_api.add_task.call_args[1]
    assert call_kwargs["content"] == "New Task"
    assert call_kwargs["priority"] == 3


@pytest.mark.asyncio
async def test_update_task_calls_correct_method(mock_todoist_api, mock_task):
    """Test that update_task calls the correct API method."""
    mock_todoist_api.update_task = Mock(return_value=mock_task)

    result = await handle_update_task({
        "task_id": "task_123",
        "content": "Updated Task"
    })

    mock_todoist_api.update_task.assert_called_once()
    call_kwargs = mock_todoist_api.update_task.call_args[1]
    assert call_kwargs["task_id"] == "task_123"
    assert call_kwargs["content"] == "Updated Task"


@pytest.mark.asyncio
async def test_get_projects_calls_correct_method(mock_todoist_api, mock_project):
    """Test that get_projects calls the correct API method."""
    mock_todoist_api.get_projects = Mock(return_value=[[mock_project]])

    result = await handle_get_projects({})

    mock_todoist_api.get_projects.assert_called_once()
    assert "Test Project" in result[0].text


@pytest.mark.asyncio
async def test_get_project_calls_correct_method(mock_todoist_api, mock_project):
    """Test that get_project calls the correct API method."""
    mock_todoist_api.get_project = Mock(return_value=mock_project)

    result = await handle_get_project({"project_id": "project_123"})

    mock_todoist_api.get_project.assert_called_once_with(project_id="project_123")
    assert "Test Project" in result[0].text


@pytest.mark.asyncio
async def test_add_project_calls_correct_method(mock_todoist_api, mock_project):
    """Test that add_project calls the correct API method."""
    mock_todoist_api.add_project = Mock(return_value=mock_project)

    result = await handle_add_project({
        "name": "New Project",
        "color": "red"
    })

    mock_todoist_api.add_project.assert_called_once()
    call_kwargs = mock_todoist_api.add_project.call_args[1]
    assert call_kwargs["name"] == "New Project"
    assert call_kwargs["color"] == "red"


@pytest.mark.asyncio
async def test_get_labels_calls_correct_method(mock_todoist_api):
    """Test that get_labels calls the correct API method."""
    mock_label = Mock()
    mock_label.id = "label_123"
    mock_label.name = "Test Label"

    mock_todoist_api.get_labels = Mock(return_value=[[mock_label]])

    result = await handle_get_labels({})

    mock_todoist_api.get_labels.assert_called_once()
    assert "Test Label" in result[0].text


@pytest.mark.asyncio
async def test_add_label_calls_correct_method(mock_todoist_api):
    """Test that add_label calls the correct API method."""
    mock_label = Mock()
    mock_label.id = "label_123"
    mock_label.name = "New Label"

    mock_todoist_api.add_label = Mock(return_value=mock_label)

    result = await handle_add_label({
        "name": "New Label",
        "color": "green"
    })

    mock_todoist_api.add_label.assert_called_once()
    call_kwargs = mock_todoist_api.add_label.call_args[1]
    assert call_kwargs["name"] == "New Label"
    assert call_kwargs["color"] == "green"


@pytest.mark.asyncio
async def test_handler_error_handling(mock_todoist_api):
    """Test that handlers properly handle API errors."""
    mock_todoist_api.complete_task = Mock(side_effect=Exception("API Error"))

    result = await handle_complete_task({"task_id": "test_123"})

    assert "Failed to complete task" in result[0].text
    assert "API Error" in result[0].text
