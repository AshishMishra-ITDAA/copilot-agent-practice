# copilot-agent-practice
Learning GitHub Copilot agent development and evaluation

## Task manager

Tasks are stored in memory as dictionaries with `title` and `completed` fields.

- `add_task(title)` adds an incomplete task and returns the current list.
  Empty or whitespace-only titles raise `ValueError`.
- `complete_task(index)` marks a task as completed.
- `delete_task(index)` removes a task.
- `get_tasks()` returns the current list.

Indexes are zero-based positions in the current list. Negative or out-of-range
indexes raise `IndexError`.

## Tests

```sh
python -m pip install -r requirements-dev.txt
python -m pytest
```
