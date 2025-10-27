# Todoist MCP Server - Usage Examples

This document provides practical examples of how to use the Todoist MCP server with Claude.

## Basic Task Management

### Viewing Tasks

**See all tasks for today:**
```
You: "What's on my plate today?"
```

**View overdue tasks:**
```
You: "Show me any overdue tasks"
```

**View high-priority tasks:**
```
You: "Show me all priority 4 tasks"
```

**View tasks for a specific project:**
```
You: "First, show me my projects. Then show me all tasks in the Work project"
```

## Creating Tasks

### Simple Task
```
You: "Add a task to review the deployment logs"
```

### Task with Priority
```
You: "Create a high-priority task to fix the authentication bug"
```

### Task with Due Date
```
You: "Add a task 'Prepare quarterly report' due next Friday"
```

### Task with Multiple Attributes
```
You: "Create a task:
- Title: Review infrastructure proposal
- Priority: 4
- Due: Tomorrow
- Project: Work
- Labels: review, urgent"
```

## Updating Tasks

### Defer Tasks
```
You: "Show me today's tasks, then defer everything except priority 4 to next Monday"
```

### Change Priority
```
You: "Find the task about updating documentation and change it to priority 3"
```

### Move to Different Project
```
You: "Move all tasks labeled 'personal' to my Personal project"
```

### Remove Due Date
```
You: "Remove the due date from the task about cleaning up old code"
```

## Completing Tasks

### Complete Single Task
```
You: "I finished the deployment. Mark that task as complete"
```

### Complete Multiple Tasks
```
You: "Show me all tasks labeled 'quick-wins'. I've finished them all, mark them complete"
```

## Advanced Workflows

### Morning Triage
```
You: "Help me triage my day:
1. Show me today's tasks
2. Show me overdue tasks
3. Based on what you see, suggest which 3 tasks I should focus on first"
```

### Overwhelm Management
```
You: "I'm completely overwhelmed. Show me all my tasks, then:
- Keep only priority 4 items for today
- Defer priority 3 items to tomorrow
- Defer everything else to next week
- Give me a summary of what's left for today"
```

### Project Organization
```
You: "Show me all my projects. I want to organize my tasks:
- Move all infrastructure tasks to the Infrastructure project
- Move all people management tasks to the Management project
- Show me what's left in Inbox"
```

### Weekly Planning
```
You: "Help me plan next week:
1. Show me all tasks due next week
2. Group them by project
3. Identify which days are heaviest
4. Suggest redistributing tasks for better balance"
```

### End of Day Review
```
You: "Let's review my day:
1. Show me what tasks I completed today (how do I check this?)
2. Show me what's left for today
3. Should I defer anything to tomorrow?"
```

## Fire Drill Scenarios

### Production Outage
```
You: "Production is down. Create a task:
- 'Investigate production outage - database connection failures'
- Priority 4
- Due today
- Project: Incidents
- Label: outage

Then defer all my other tasks for today to tomorrow"
```

### Urgent Request from Leadership
```
You: "CEO needs a report by EOD. Create that task as priority 4, then show me
what else I have today so I can decide what to defer"
```

## Label Management

### View and Apply Labels
```
You: "Show me my labels. Then add the 'blocked' label to the task about
upgrading the authentication system"
```

### Filter by Label
```
You: "Show me all tasks with the 'waiting' label"
```

## Using Filters

Todoist supports powerful filter queries. Here are some examples:

### Filter Syntax Examples
```
You: "Show me tasks with filter: 'today & p1'"
     (Today's tasks with priority 1 / highest priority)

You: "Show me tasks with filter: 'overdue & @work'"
     (Overdue tasks with @work label)

You: "Show me tasks with filter: '7 days & !@waiting'"
     (Tasks due in next 7 days, excluding 'waiting' label)

You: "Show me tasks with filter: 'assigned to: me & !subtask'"
     (Tasks assigned to you that aren't subtasks)
```

### Common Filters
- `today` - Tasks due today
- `overdue` - Overdue tasks
- `7 days` - Tasks due in next 7 days
- `no date` - Tasks with no due date
- `p1` / `p2` / `p3` / `p4` - Tasks by priority
- `@label` - Tasks with specific label
- `#project` - Tasks in specific project

## Tips for Effective Use

### Be Conversational
You don't need to use exact command syntax. Claude understands natural language:
- Instead of: "Execute todoist_get_tasks with filter='today'"
- Just say: "What do I need to do today?"

### Chain Operations
Claude can perform multiple operations in sequence:
```
You: "Show me my overdue tasks, change them all to priority 3, and defer them to tomorrow"
```

### Ask for Summaries
```
You: "Give me a summary of my task load this week"
```

### Get Recommendations
```
You: "Based on my tasks, what should I focus on today?"
```

### Batch Operations
```
You: "Show me all tasks in my Inbox. For each one, suggest which project it should go in,
then move them accordingly"
```

## Troubleshooting Examples

### Finding Task IDs
```
You: "Show me tasks about authentication - I need to update one"
```
Claude will display tasks with their IDs, which you can then use for updates.

### Checking Project IDs
```
You: "What's the ID for my Work project?"
```
Use this before creating tasks in specific projects.

### Verifying Changes
```
You: "Show me the task with ID 123456789 to confirm it was updated correctly"
```

## ADHD-Friendly Patterns

### Reduce Cognitive Load
```
You: "I can only handle 3 tasks today. Show me everything, pick the 3 most important,
and defer the rest to tomorrow"
```

### Break Down Overwhelm
```
You: "I have too many tasks. Show me just the urgent ones (priority 4)"
```

### Time-Box Planning
```
You: "I have 2 hours. Show me tasks I can complete in that time"
```

### External Memory
```
You: "Add everything I mentioned in our conversation as tasks with appropriate priorities"
```

### Decision Paralysis Helper
```
You: "I don't know what to work on. Show me my tasks and pick one for me to start with"
```

## Integration with Other Workflows

### Git Workflow
```
You: "I'm starting work on the authentication feature. Create a task to track it,
and show me what else is in progress"
```

### Meeting Follow-ups
```
You: "From our conversation, create tasks for:
- Follow up with Sarah about the proposal (due Friday)
- Review the architecture doc (priority 3, due next week)
- Schedule 1:1 with the team (due this week)"
```

### Code Review Management
```
You: "Create a task for reviewing PR #123, priority 3, due today"
```

---

Remember: The more context you give Claude about your situation, the better it can help you manage your tasks effectively!
