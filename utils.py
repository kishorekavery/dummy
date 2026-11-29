"""Small helper functions used by the CLI."""

from typing import Iterable

from models import Task


def next_id(tasks: Iterable[Task]) -> int:
    """Return an id larger than every existing task id."""
    return max((task.id for task in tasks), default=0) + 1


def format_task(task: Task) -> str:
    """Render one task as a human-readable line."""
    mark = "x" if task.done else " "
    return f"[{mark}] {task.id}: {task.title}"


def print_tasks(tasks: Iterable[Task]) -> None:
    """Print every task, or a friendly message when there are none."""
    tasks = list(tasks)
    if not tasks:
        print("No tasks yet. Add one with: python main.py add <title>")
        return
    for task in tasks:
        print(format_task(task))
