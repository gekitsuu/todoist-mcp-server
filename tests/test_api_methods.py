"""Test that we're calling valid Todoist API methods."""

import pytest
from todoist_api_python.api import TodoistAPI


class TestAPIMethodValidation:
    """Validate that all API methods we call actually exist."""

    def test_complete_task_method_exists(self):
        """Test that complete_task method exists (not close_task)."""
        # This test would have caught the close_task bug
        assert hasattr(TodoistAPI, 'complete_task'), \
            "TodoistAPI should have 'complete_task' method"
        assert not hasattr(TodoistAPI, 'close_task'), \
            "TodoistAPI does not have 'close_task' method - use 'complete_task' instead"

    def test_task_methods_exist(self):
        """Test that all task-related methods exist."""
        required_methods = [
            'get_task',
            'get_tasks',
            'add_task',
            'update_task',
            'complete_task',
            'uncomplete_task',
            'delete_task',
            'move_task',
            'add_task_quick',
            'filter_tasks',
        ]

        for method in required_methods:
            assert hasattr(TodoistAPI, method), \
                f"TodoistAPI should have '{method}' method"

    def test_project_methods_exist(self):
        """Test that all project-related methods exist."""
        required_methods = [
            'get_project',
            'get_projects',
            'add_project',
            'update_project',
            'delete_project',
            'archive_project',
            'unarchive_project',
        ]

        for method in required_methods:
            assert hasattr(TodoistAPI, method), \
                f"TodoistAPI should have '{method}' method"

    def test_label_methods_exist(self):
        """Test that all label-related methods exist."""
        required_methods = [
            'get_label',
            'get_labels',
            'add_label',
            'update_label',
            'delete_label',
            'get_shared_labels',
        ]

        for method in required_methods:
            assert hasattr(TodoistAPI, method), \
                f"TodoistAPI should have '{method}' method"

    def test_comment_methods_exist(self):
        """Test that all comment-related methods exist."""
        required_methods = [
            'get_comment',
            'get_comments',
            'add_comment',
            'update_comment',
            'delete_comment',
        ]

        for method in required_methods:
            assert hasattr(TodoistAPI, method), \
                f"TodoistAPI should have '{method}' method"

    def test_section_methods_exist(self):
        """Test that all section-related methods exist."""
        required_methods = [
            'get_section',
            'get_sections',
            'add_section',
            'update_section',
            'delete_section',
        ]

        for method in required_methods:
            assert hasattr(TodoistAPI, method), \
                f"TodoistAPI should have '{method}' method"

    def test_completed_task_methods_exist(self):
        """Test that completed task query methods exist."""
        required_methods = [
            'get_completed_tasks_by_completion_date',
            'get_completed_tasks_by_due_date',
        ]

        for method in required_methods:
            assert hasattr(TodoistAPI, method), \
                f"TodoistAPI should have '{method}' method"

    def test_collaborator_methods_exist(self):
        """Test that collaborator methods exist."""
        required_methods = [
            'get_collaborators',
        ]

        for method in required_methods:
            assert hasattr(TodoistAPI, method), \
                f"TodoistAPI should have '{method}' method"
