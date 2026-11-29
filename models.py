"""Data model for the to-do app."""

from dataclasses import dataclass, asdict
from typing import Any, Dict


@dataclass
class Task:
    """A single task with a unique id, title and completion flag."""

    id: int
    title: str
    done: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """Return the task as a JSON-serialisable dictionary."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """Build a Task from a dictionary loaded from storage."""
        return cls(
            id=int(data["id"]),
            title=str(data["title"]),
            done=bool(data.get("done", False)),
        )
