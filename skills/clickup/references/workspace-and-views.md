# Workspace structure, views, and webhooks

## Hierarchy (spaces, folders, lists)

| Command | What it does |
| --- | --- |
| `cup spaces [--name partial] [--my] [--archived]` | List or filter workspace spaces |
| `cup folders <spaceId> [--name partial] [--archived]` | List folders in a space (with their lists; JSON includes `parent_folder` for subfolders) |
| `cup lists <spaceId> [--name partial] [--archived]` | List lists in a space (including folder lists) |
| `cup shared` | List shared spaces, folders, and lists |
| `cup space-create <name>` | Create a space |
| `cup space-rename <spaceId> <newName>` | Rename a space |
| `cup space-delete <spaceId> [--confirm]` | Delete a space (**DESTRUCTIVE**, requires `--confirm` non-interactively) |
| `cup folder-create <spaceId> <name>` | Create a folder in a space |
| `cup folder-rename <folderId> <newName>` | Rename a folder |
| `cup folder-delete <folderId> [--confirm]` | Delete a folder (**DESTRUCTIVE**, requires `--confirm` non-interactively) |
| `cup list-create <spaceId> <name> [--folder folderId] [--copy-statuses-from id]` | Create a list in a space or folder |
| `cup list-rename <listId> <newName>` | Rename a list |
| `cup list-delete <listId> [--confirm]` | Delete a list (**DESTRUCTIVE**, requires `--confirm` non-interactively) |
| `cup list-from-template <name> --template <id> [--space id] [--folder id]` | Create a list from a template |

## Members, tags, templates, and metadata

| Command | What it does |
| --- | --- |
| `cup members` | List workspace members (username, ID, email) |
| `cup groups` | List user groups/teams (handle, name, UUID, member count) for `--group-assignee` |
| `cup plan` | Show workspace plan and usage |
| `cup task-types` | List custom task types (for `--custom-item-id`) |
| `cup templates` | List task templates (for `--template`) |
| `cup list-templates` | List list templates (for `list-from-template`) |
| `cup folder-templates` | List folder templates |
| `cup tags <spaceId>` | List tags in a space |
| `cup tag-create <spaceId> <name> [--fg color] [--bg color]` | Create a space tag |
| `cup tag-update <spaceId> <tagName> --name <newName> [--fg c] [--bg c]` | Update a space tag |
| `cup tag-delete <spaceId> <name>` | Delete a space tag |

## Views and webhooks

All commands accepting a `<viewId>` also accept full ClickUp view URLs (`https://app.clickup.com/<workspace>/v/<type>/<viewId>`).

| Command | What it does |
| --- | --- |
| `cup views <id> [--space\|--folder\|--workspace]` | List views on a list (default), space, folder, or workspace (`cup views any --workspace`) |
| `cup view <viewId>` | Get view details |
| `cup view-tasks <viewId> [--me]` | List tasks in a view (`--me` filters to you) |
| `cup view-create <listId> <name> -t <type> [--group-by field]` | Create a view on a list |
| `cup view-update <viewId> [-n name] [--group-by field]` | Update a view |
| `cup view-delete <viewId> [--confirm]` | Delete a view (**DESTRUCTIVE**) |
| `cup webhook list` | List webhooks in the workspace |
| `cup webhook create --url <url> --events <events> [--space\|--folder\|--list\|--task <id>]` | Create a webhook |
| `cup webhook update <webhookId> [--url u] [--events e] [--status s]` | Update a webhook |
| `cup webhook delete <webhookId> [--confirm]` | Delete a webhook (**DESTRUCTIVE**) |

Always confirm the target ID with the user before running any destructive delete command (`space-delete`, `folder-delete`, `list-delete`, `view-delete`, `webhook delete`).

## Examples

```bash
cup spaces --name "Engineering"
cup folders <spaceId>
cup lists <spaceId>
cup space-create "New Space"
cup folder-create <spaceId> "Q2"
cup list-create <spaceId> "Backlog"
cup list-create <spaceId> "Sprint" --folder <folderId>
cup space-rename <spaceId> "Platform"
cup folder-rename <folderId> "Q3"
cup list-rename <listId> "Sprint 12"
cup members
cup groups
cup task-types
cup templates
```
