# Tests

This directory contains the test suite for the Todoist MCP server.

## Test Coverage

The test suite includes:

1. **API Method Validation Tests** (`test_api_methods.py`)
   - Validates that all Todoist API methods we call actually exist
   - **Would have caught the `close_task` vs `complete_task` bug**
   - Ensures we're not calling deprecated or non-existent methods

2. **Handler Function Tests** (`test_handlers.py`)
   - Unit tests for all MCP handler functions
   - Mocks the Todoist API to test logic without making real API calls
   - Tests error handling and parameter validation
   - Verifies correct API methods are called with correct parameters

## Running Tests

### Install Test Dependencies

```bash
source venv/bin/activate
pip install pytest pytest-asyncio
```

### Run All Tests

```bash
PYTHONPATH=src pytest tests/ -v
```

### Run Specific Test File

```bash
PYTHONPATH=src pytest tests/test_api_methods.py -v
```

### Run Specific Test

```bash
PYTHONPATH=src pytest tests/test_api_methods.py::TestAPIMethodValidation::test_complete_task_method_exists -v
```

## Test Examples

### API Method Validation

This test would have caught the bug where we called `close_task` instead of `complete_task`:

```python
def test_complete_task_method_exists(self):
    """Test that complete_task method exists (not close_task)."""
    assert hasattr(TodoistAPI, 'complete_task'), \
        "TodoistAPI should have 'complete_task' method"
    assert not hasattr(TodoistAPI, 'close_task'), \
        "TodoistAPI does not have 'close_task' - use 'complete_task'"
```

### Handler Function Testing

```python
@pytest.mark.asyncio
async def test_complete_task_calls_correct_method(mock_todoist_api):
    """Test that complete_task calls the correct API method."""
    mock_todoist_api.complete_task = Mock(return_value=True)

    result = await handle_complete_task({"task_id": "test_123"})

    # Verify the correct method was called
    mock_todoist_api.complete_task.assert_called_once_with(task_id="test_123")
    assert "marked as complete" in result[0].text
```

## Adding New Tests

When adding new handler functions:

1. Add method validation test in `test_api_methods.py`
2. Add handler function test in `test_handlers.py`
3. Mock external API calls
4. Test both success and error cases
5. Verify correct API methods are called

## CI/CD

To run tests in CI/CD:

```yaml
- name: Run tests
  run: |
    pip install pytest pytest-asyncio
    PYTHONPATH=src pytest tests/ -v
```

## Test Structure

```
tests/
├── __init__.py                 # Test package init
├── test_api_methods.py         # API method validation
├── test_handlers.py            # Handler function tests
└── README.md                   # This file
```

## Why These Tests Matter

The `close_task` bug demonstrated the importance of:

1. **Method validation tests** - Catch typos and API changes early
2. **Mock-based testing** - Verify correct methods are called
3. **Comprehensive coverage** - Test all handler functions

Without these tests, bugs like calling non-existent methods would only be caught at runtime in production.
