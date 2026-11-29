"""Command-line entry point for the to-do app.

Usage examples:
    python main.py add "Buy milk"
    python main.py list
    python main.py done 1
    python main.py remove 1
"""

import argparse

from models import Task
from storage import load_tasks, save_tasks
from utils import next_id, print_tasks


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="A tiny to-do manager")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a new task")
    add.add_argument("title", help="text of the task")

    sub.add_parser("list", help="show all tasks")

    done = sub.add_parser("done", help="mark a task as done")
    done.add_argument("id", type=int, help="id of the task")

    remove = sub.add_parser("remove", help="delete a task")
    remove.add_argument("id", type=int, help="id of the task")

    return parser


def main() -> None:
    args = build_parser().parse_args()
    tasks = load_tasks()

    if args.command == "add":
        tasks.append(Task(id=next_id(tasks), title=args.title))
        save_tasks(tasks)
        print(f"Added task {tasks[-1].id}.")
    elif args.command == "list":
        print_tasks(tasks)
    elif args.command == "done":
        for task in tasks:
            if task.id == args.id:
                task.done = True
                save_tasks(tasks)
                print(f"Marked task {args.id} as done.")
                break
        else:
            print(f"No task with id {args.id}.")
    elif args.command == "remove":
        remaining = [task for task in tasks if task.id != args.id]
        if len(remaining) == len(tasks):
            print(f"No task with id {args.id}.")
        else:
            save_tasks(remaining)
            print(f"Removed task {args.id}.")


if __name__ == "__main__":
    main()
