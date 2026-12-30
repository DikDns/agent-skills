# Creating, updating, moving, deleting, and bulk-editing tasks

## Commands

| Command | What it does |
| --- | --- |
| `cup create -n name [-l listId\|sprint:current] [--parent parentId] [-d desc\|--description-file path] [-s status] [--priority p] [--due-date d] [--start-date d] [--time-estimate t] [--assignee id\|me] [--group-assignee uuid\|@handle,...] [--tags t] [--custom-item-id n] [--template id] [--field "Name" val]` | Create a task (`--list` is optional when `--parent` is given and accepts `sprint:current`; `--description-file` reads Markdown from a file or `-` for stdin) |
| `cup update <id> [-n name] [-d desc\|--description-file path] [-s status] [--priority p] [--due-date d\|none] [--start-date d] [--time-estimate t] [--assignee id\|me] [--remove-assignee id\|me] [--group-assignee uuid\|@handle] [--remove-group-assignee uuid\|@handle] [--parent id] [--archive] [--unarchive] [--type type] [--field "Name" val]` | Update task fields |
| `cup assign <id> [--to ids\|me] [--remove ids\|me] [--group uuid\|@handle,...] [--remove-group uuid\|@handle,...]` | Assign or unassign users and groups (comma-separated values supported) |
| `cup depend <id> [--on taskId] [--blocks taskId] [--remove]` | Add or remove task dependencies |
| `cup move <id> [--to listId\|sprint:current] [--remove listId]` | Add/remove task from lists. **`--to` + `--remove` changes the task's home list** (v3 `home_list` endpoint with auto status mapping). `--to` alone adds multi-list membership |
| `cup tag <id> [--add tags] [--remove tags]` | Add or remove tags on a task |
| `cup link <taskId> <linksTo> [--remove]` | Link or unlink tasks (both IDs must be the same type: both custom or both native) |
| `cup duplicate <taskId>` | Duplicate a task |
| `cup merge <sourceTaskId> <intoTaskId> [--confirm]` | Merge source task into target (**DESTRUCTIVE**, deletes source) |
| `cup delete <id> [--confirm]` | Delete a task (**DESTRUCTIVE**, requires `--confirm` non-interactively) |
| `cup bulk status <status> <taskIds...>` | Bulk update status |
| `cup bulk assign <taskIds...> [--to userId\|me] [--remove userId\|me]` | Bulk assign or unassign a user |
| `cup bulk due-date <date\|none\|clear> <taskIds...>` | Bulk set or clear due dates |
| `cup bulk tag <tagName> <taskIds...> [--remove]` | Bulk add or remove a tag |
| `cup bulk priority <taskIds...> --to <priority>` | Bulk set priority |
| `cup bulk field <taskIds...> --set "Name" value` | Bulk set a custom field value |
| `cup bulk move <taskIds...> --to <listId>` | Bulk move tasks to a destination list |

## Flags and gotchas

- **Never use `-p` for `--parent`.** `-p` is the global `--profile` flag. Always write `--parent <taskId>`.
- **`--priority`.** Accepts names (`urgent`, `high`, `normal`, `low`) or numbers (`1`-`4`).
- **`--due-date` / `--start-date`.** `YYYY-MM-DD` (date only), `YYYY-MM-DDTHH:MM` (user timezone), or full ISO 8601 with offset. Time-of-day formats set `due_date_time: true` in ClickUp.
- **`--time-estimate`.** Duration (`"2h"`, `"30m"`, `"1h30m"`) or raw milliseconds.
- **`--tags`.** Comma-separated (e.g., `--tags "bug,frontend"`).
- **`--custom-item-id` / `--template`.** Discover IDs with `cup task-types` and `cup templates`.
- **`--group-assignee`.** Discover handles/UUIDs with `cup groups`.
- **Delete safety.** Confirm the task ID with the user before running `cup delete` or `cup merge`.
- **Mutation retries.** Gateway/transport failures are not auto-retried on writes; inspect remote state before retrying.

## Multiline markdown descriptions

Prefer `--description-file <path>` (or `-` for stdin) to bypass shell quoting, or use a quoted heredoc `"$(cat <<'EOF' ... EOF)"`. Never split `$'...'` with `'\''` for an apostrophe—the tail drops into normal single quotes and `\n` renders as literal text. Plain double quotes execute backticks.

```bash
# Preferred: file or stdin
cup create -n "Improve onboarding" -l <listId> --description-file /tmp/desc.md
cup update <taskId> --description-file /tmp/desc.md
printf '## Notes\n\nTeam'\''s update with `code`.' | cup update <taskId> --description-file -

# Inline multiline: quoted heredoc preserves backticks, newlines, and apostrophes
cup create -n "Improve onboarding" -l <listId> -d "$(cat <<'EOF'
## Overview

Refresh the team's onboarding docs. Use `init()` first.

## Goals

- Goal one
- Goal two
EOF
)"
```

## Examples

```bash
cup update abc123def -s "done"
cup update abc123def --priority high --due-date 2025-03-15
cup update abc123def --due-date 2025-03-15T14:30
cup update abc123def --due-date 2025-03-15T14:30:00Z
cup create -n "Fix the thing" --parent abc123def
cup create -n "Fix bug" -l <listId> --priority urgent --tags "bug,frontend"
cup create -n "Bug fix" -l sprint:current
cup create -n "Q3 Roadmap" -l <listId> --custom-item-id 1
cup create -n "New story" -l <listId> --field "Story Points" 5 --field "Stage" "In Review"
cup assign abc123def --to 12345,67890
cup assign abc123def --to me --group @backend
cup update abc123def --group-assignee @mobile-team
cup update abc123def --remove-group-assignee @backend
cup depend task3 --on task2
cup move task1 --to list2
cup move task1 --to list2 --remove list1
cup move task1 --to sprint:current --remove list1
cup tag abc123def --add "bug,frontend"
cup link abc123 def456
cup delete abc123def --confirm
```
