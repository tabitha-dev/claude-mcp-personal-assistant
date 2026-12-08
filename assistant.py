"""My personal AI assistant: notes and tasks that Claude can use."""
import json
from datetime import date
from pathlib import Path

from mcp.server import MCPServer

mcp = MCPServer("Personal Assistant")

# Everything is saved in one JSON file next to this script.
DATA = Path(__file__).parent / "assistant_data.json"


def load() -> dict:
    if DATA.exists():
        return json.loads(DATA.read_text())
    return {"notes": [], "tasks": []}


def save(data: dict) -> None:
    DATA.write_text(json.dumps(data, indent=2))


@mcp.tool()
def add_task(title: str, due: str = "") -> str:
    """Add a task to my to-do list. due is optional, like 2026-12-12."""
    data = load()
    data["tasks"].append({"title": title, "due": due, "done": False})
    save(data)
    return f"Added task: {title}"


@mcp.tool()
def list_tasks(include_done: bool = False) -> list[dict]:
    """List my tasks. Set include_done to true to see finished ones too."""
    tasks = load()["tasks"]
    return [t for t in tasks if include_done or not t["done"]]


@mcp.tool()
def complete_task(title: str) -> str:
    """Mark the task with this title as done."""
    data = load()
    for task in data["tasks"]:
        if task["title"].lower() == title.lower():
            task["done"] = True
            save(data)
            return f"Done: {task['title']}"
    return f"No task called {title}"


@mcp.tool()
def save_note(text: str) -> str:
    """Save a note with today's date."""
    data = load()
    data["notes"].append({"date": date.today().isoformat(), "text": text})
    save(data)
    return "Note saved."


@mcp.tool()
def search_notes(keyword: str) -> list[dict]:
    """Find notes that contain a keyword."""
    return [n for n in load()["notes"] if keyword.lower() in n["text"].lower()]


@mcp.prompt()
def plan_my_day() -> str:
    """Plan my day from my open tasks."""
    return "Look at my open tasks and give me a short plan for today, most urgent first."


if __name__ == "__main__":
    mcp.run()
