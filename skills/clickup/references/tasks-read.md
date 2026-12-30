# Reading, searching, and summarizing tasks

## Commands

| Command | What it returns |
| --- | --- |
| `cup tasks [--status s] [--name q] [--type t] [--list id] [--space id] [--all] [--include-closed] [--assignee id\|me] [--tag t] [--due-before d] [--due-after d] [--created-after d] [--created-before d] [--field "Name" val]` | Tasks assigned to `me` (pass `--all` for all assignees) |
| `cup assigned [--status s] [--include-closed]` | All tasks assigned to `me`, grouped by status |
| `cup search [query] [--status s] [--list id] [--space id] [--all] [--include-closed] [--assignee id\|me] [--tag t] [--due-before d] [--due-after d] [--created-after d] [--created-before d] [--field "Name" val]` | Search tasks by name, or filter without a query (`--all` for all assignees) |
| `cup task <id>` | Single task details (custom fields, checklists, attachments, deps, links) |
| `cup subtasks <id> [--status s] [--name q] [--include-closed]` | Subtasks of a task (open only unless `--include-closed`) |
| `cup activity <id>` | Task details and comment history combined |
| `cup sprint [--status s] [--space nameOrId] [--folder id] [--include-closed]` | Tasks in the active sprint (auto-detected) |
| `cup sprints [--space nameOrId]` | List all sprints (marks active with `*`) |
| `cup inbox [--days n] [--include-closed]` | Tasks updated in the last `n` days (default 30) |
| `cup summary [--hours n]` | Standup summary: completed, in-progress, and overdue |
| `cup overdue [--all] [--include-closed]` | Tasks past due date, most overdue first |
| `cup time-in-status <id>` | Duration a task has spent in each status |
| `cup task-members <taskId>` | Members with access to a task |
| `cup open <query>` | Open a task in the browser by ID or name |

## Flags and conventions

- **Task IDs and URLs.** Accepts native IDs (`abc123def`), custom IDs (`PROJ-123`), or full ClickUp URLs (`https://app.clickup.com/t/<id>` or `https://app.clickup.com/t/<workspace>/<id>`).
- **Default assignee scope.** `tasks`, `search`, `overdue`, and `assigned` return only tasks assigned to `me`. Pass `--all` to search across all assignees.
- **`--status`.** Fuzzy matching (exact > starts-with > contains); prints the resolved status to stderr.
- **`--type`.** `task` (regular) or a custom task type name/ID (e.g., `initiative`, `Bug`).
- **`--space` / `--name`.** `--space` accepts a partial name or exact ID; `--name` is case-insensitive partial match.
- **`--field "Name" value`.** Requires `--list` on `tasks` and `search` to resolve field names to IDs.
- **Date filters.** `--due-before`, `--due-after`, `--created-before`, `--created-after` accept `YYYY-MM-DD`.
- **`cup sprint` detection.** Auto-detects the active sprint by folder name (`sprint`/`iteration`/`cycle`/`scrum`) and parses multiple date formats. Override with `--folder <id>`, `cup config set sprintFolderId <id>`, or a favorited `sprint-folder`.

## Examples

### Investigate a task

```bash
cup task abc123def
cup subtasks abc123def
cup subtasks abc123def --include-closed
cup activity abc123def
```

### Find tasks and standups

```bash
cup tasks --status "in progress"
cup tasks --name "login"
cup tasks --type initiative
cup tasks --list 12345 --all
cup tasks --tag "bug" --status "to do"
cup tasks --list 123 --field "Sprint" "Week 1"
cup tasks --due-before 2026-04-01
cup tasks --assignee me --created-after 2026-03-01
cup search "payment flow"
cup search auth --status "prog"
cup search "auth" --list 123 --space 456
cup search --assignee me --status "in progress"
cup sprint
cup assigned
cup overdue
cup inbox --days 7
cup summary
cup summary --hours 48
```
