"""Persistence layer: read and write tasks to a JSON file."""

import json
from pathlib import Path
from typing import List

from models import Task

DEFAULT_PATH = Path(__file__).with_name("tasks.json")


def load_tasks(path: Path = DEFAULT_PATH) -> List[Task]:
    """Load all tasks from *path*. Returns an empty list if it doesn't exist."""
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as file:
        raw = json.load(file)
    return [Task.from_dict(item) for item in raw]


def save_tasks(tasks: List[Task], path: Path = DEFAULT_PATH) -> None:
    """Write all *tasks* to *path* as JSON."""
    with path.open("w", encoding="utf-8") as file:
        json.dump([task.to_dict() for task in tasks], file, indent=2)
