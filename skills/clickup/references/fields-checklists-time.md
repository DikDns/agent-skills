# Custom fields, checklists, and time tracking

## Custom fields

| Command | What it does |
| --- | --- |
| `cup fields <listId>` | List custom fields on a list (type, required, options) |
| `cup field <id> [--set "Name" value\|--set "Name" --value-file path] [--remove "Name"]` | Set or remove custom field values (`--value-file` reads from a file or `-` for stdin for long/free-text values) |
| `cup field-create <name> -t <type> [-d desc] [--options "a,b,c"] [--required] [--list id] [--lists id1,id2]` | Create a custom field workspace-wide (default), on one list (`--list`), or in bulk across lists (`--lists`, parallel with per-list reporting) |

### Custom field conventions

- `cup field --set` supports: `text`, `number`, `checkbox` (`true`/`false`), `dropdown` (option name), `labels` (comma-separated names), `date` (`YYYY-MM-DD`), `url`, `email`, `emoji`/`rating` (`0`-`5`), `manual_progress` (`0`-`100`), `tasks`/`relationship` (comma-separated task IDs), and `users`/`people` (comma-separated user IDs).
- Field and option names resolve case-insensitively; errors list available fields and options.
- `cup field-create` requires `--options "a,b,c"` for `drop_down` and `labels` types; other types do not need `--options`.

## Checklists

| Command | What it does |
| --- | --- |
| `cup checklist view <id>` | View checklists on a task |
| `cup checklist create <id> <name>` | Create a checklist on a task |
| `cup checklist delete <checklistId>` | Delete a checklist |
| `cup checklist add-item <checklistId> <name> [--parent itemId]` | Add an item (nest under another item with `--parent`) |
| `cup checklist edit-item <checklistId> <itemId> [--name n] [--resolved] [--unresolved] [--assignee id] [--parent itemId\|null]` | Edit a checklist item (reparent with `--parent`; pass `"null"` to unnest) |
| `cup checklist delete-item <checklistId> <itemId>` | Delete a checklist item |

## Time tracking

| Command | What it does |
| --- | --- |
| `cup time start <taskId> [-d desc]` | Start a timer on a task |
| `cup time stop` | Stop the running timer |
| `cup time status` | Show the running timer |
| `cup time log <taskId> <duration> [-d desc]` | Log a manual entry (e.g., `"2h"`, `"30m"`, `"1h30m"`) |
| `cup time list [--days n] [--task id] [--all]` | List your recent time entries (`--all` for team) |
| `cup time update <timeEntryId> [-d desc] [--duration dur]` | Update a time entry |
| `cup time delete <timeEntryId>` | Delete a time entry |
| `cup time estimate-by-user <taskId> <userId> <duration> [--replace]` | Set a per-user time estimate |

## Examples

```bash
cup fields <listId>
cup field abc123def --set "Story Points" 5
cup field abc123def --set "Standup 4 - 6/25" --value-file /tmp/note.md

cup checklist create abc123def "QA Steps"
cup checklist add-item <clId> "Run unit tests"
cup checklist add-item <clId> "Sub step" --parent <itemId>
cup checklist edit-item <clId> <itemId> --resolved
cup checklist edit-item <clId> <itemId> --parent <newParent>

cup time start abc123def -d "Working on feature"
cup time stop
cup time log abc123def 2h -d "Code review"
```
