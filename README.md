# Claude + MCP Personal AI Assistant

Build your own AI assistant with Claude Desktop, Python, and the Model Context Protocol (MCP). This is the companion project for the Tabitha Dev tutorial.

## What you'll build

| Tool | What it does |
|---|---|
| `add_task(title, due="")` | Add a task |
| `list_tasks(include_done=False)` | List open tasks or all tasks |
| `complete_task(title)` | Mark a task done |
| `save_note(text)` | Save a dated note |
| `search_notes(keyword)` | Find notes by keyword |

Reusable prompt: `plan_my_day`.

## Requirements

- Python 3.10+ (3.11+ recommended)
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [Claude Desktop](https://claude.com/download), opened at least once before installing the server
- Node.js/npm if required by MCP Inspector

This tutorial uses MCP Python SDK v2, with `from mcp.server import MCPServer`. Older v1 FastMCP import examples are not compatible with v2.

## Get started

```bash
git clone https://github.com/tabitha-dev/claude-mcp-personal-assistant.git
cd claude-mcp-personal-assistant
uv sync
uv run mcp dev assistant.py
```

In MCP Inspector, list the tools, call add_task with a sample title and then list_tasks. Try saving and searching a sample note. Test the plan_my_day prompt.

## Connect to Claude Desktop

```bash
uv run mcp install assistant.py
```

Fully quit and reopen Claude Desktop. Check Settings > Developer > Edit Config if you need to inspect the configuration. Use absolute paths. Try asking Claude to add a task, list tasks, save a note, and plan your day. Review any tool approval requests before allowing them.

## Data and privacy

Tasks and notes are saved in `assistant_data.json` next to the script. The file is ignored by Git. Local storage does not mean all processing is local: data returned by tools may be sent to Claude for processing. Use sample data, avoid secrets or sensitive information, and only connect servers you trust. The server is designed for single-user learning, not concurrent or production use. It does not provide encryption, authentication, or automatic backups.

## Troubleshooting

1. Use absolute paths in Claude Desktop configuration.
2. Fully restart Claude Desktop after config changes.
3. Do not use print() inside the server; stdout carries the stdio protocol. Use logging to stderr.
4. Check the MCP server logs: `~/Library/Logs/Claude` on macOS or `%APPDATA%\\Claude\\logs` on Windows. Look for `mcp-server-<name>.log`.

## Coding challenge

Add a sixth tool, `delete_task(title)`, with the tool decorator, a clear docstring, type hints, and a helpful return message. Test matching and missing titles in Inspector.

## Official resources

- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [SDK documentation](https://py.sdk.modelcontextprotocol.io/)
- [Connecting to a real host](https://py.sdk.modelcontextprotocol.io/get-started/real-host/)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector)

## Tabitha Dev

[YouTube](https://www.youtube.com/@tabitha-dev) · [Portfolio](https://code.tabitha.dev/)

Software Engineering, Made Simple. Learn it. Run it. Understand it.
