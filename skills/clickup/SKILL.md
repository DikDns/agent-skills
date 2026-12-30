---
name: clickup
description: 'Use when reading or changing anything in ClickUp via the `cup` CLI: tasks, subtasks, sprints, standups, bulk updates, comments, attachments, custom fields, checklists, time tracking, goals, key results, Docs, Chat, views, webhooks, workspace structure (spaces, folders, lists, tags, templates, members), export/archiving, auth, profiles, saved filters, or favorites.'
---

# clickup

Reference router for the ClickUp CLI (`cup`, skill version 1.46.2). Read only the matching file under `references/` before running commands in that area, or run `cup <command> --help` for full flag details.

## Global rules

- **Output and help.** Piped output defaults to compact Markdown tables (`cup task <id>` outputs a Markdown summary). Pass `--json` (or set `CU_OUTPUT=json`) only when structured JSON parsing is needed. Every command supports `--help` and `--json`.
- **Profiles (`-p`).** `-p` / `--profile <name>` is always global and overrides `CU_PROFILE`. Never pass `-p` for `--parent` (it fails with `Profile "<taskId>" not found`); always write `--parent <taskId>`.
- **IDs and URLs.** Commands accepting a task ID accept native IDs (`abc123def`), custom IDs (`PROJ-123`), or full ClickUp task URLs (`https://app.clickup.com/t/...`). Commands accepting a view ID also accept full ClickUp view URLs.
- **Default task scope.** `tasks`, `search`, `overdue`, and `assigned` default to tasks assigned to `me`. Pass `--all` to include other assignees (important for team-wide items or parent initiatives).
- **Session discovery.** Run `cup filter list` at session start if the workspace uses saved shortcuts.
- **Multiline markdown.** Pass `--description-file`, `--message-file`, `--content-file`, or `--value-file` (or `-` for stdin), or use a quoted heredoc `"$(cat <<'EOF' ... EOF)"`. Never split a `$'...'` string with `'\''`.
- **Delete safety.** Always confirm the exact ID with the user before running destructive commands (`delete`, `list-delete`, `folder-delete`, `space-delete`, `merge`, `view-delete`, `webhook delete`, `chat channel-delete`, `chat message-delete`), even when passing `--confirm`.
- **Errors and retries.** Exit code is `1` on errors (`cup auth --json` / `CU_OUTPUT=json` prints auth errors as JSON on stdout; other errors go to stderr). HTTP 429 retries up to 3 times; 502/503/504 retries GET/HEAD only. Check remote state before retrying failed mutations.

## Command references

Open the matching reference file for syntax, flags, conventions, and examples:

| Reference | Commands and scope |
| --- | --- |
| [references/setup-and-config.md](references/setup-and-config.md) | Install, version check, `init`, `auth`, `profile`, `config`, `filter`, `favorite`, `completion`, `skill`, output modes, TTY mode |
| [references/tasks-read.md](references/tasks-read.md) | `tasks`, `assigned`, `search`, `task`, `subtasks`, `activity`, `inbox`, `summary`, `overdue`, `sprint`, `sprints`, `time-in-status`, `task-members`, `open` |
| [references/tasks-write.md](references/tasks-write.md) | `create`, `update`, `assign`, `depend`, `move`, `tag`, `link`, `duplicate`, `merge`, `delete`, `bulk` (`status`, `assign`, `due-date`, `tag`, `priority`, `field`, `move`), multiline markdown |
| [references/comments-and-attachments.md](references/comments-and-attachments.md) | `comments`, `comment`, `comment-edit`, `comment-delete`, `replies`, `reply`, `list-comments`, `list-comment`, `view-comments`, `view-comment`, `attachments`, `attach`, `attach-get` |
| [references/fields-checklists-time.md](references/fields-checklists-time.md) | `fields`, `field`, `field-create`, `checklist` (`view`, `create`, `delete`, `add-item`, `edit-item`, `delete-item`), `time` (`start`, `stop`, `status`, `log`, `list`, `update`, `delete`, `estimate-by-user`) |
| [references/workspace-and-views.md](references/workspace-and-views.md) | `spaces`, `folders`, `lists`, `shared`, `space-*`, `folder-*`, `list-*`, `list-from-template`, `members`, `groups`, `plan`, `tags`, `tag-*`, `task-types`, `templates`, `list-templates`, `folder-templates`, `views`, `view`, `view-tasks`, `view-*`, `webhook` |
| [references/docs-and-goals.md](references/docs-and-goals.md) | `docs`, `doc`, `doc-pages`, `doc-create`, `doc-page-create`, `doc-page-edit`, `doc-delete`, `doc-page-delete`, `goals`, `goal-*`, `key-results`, `key-result-*` |
| [references/chat.md](references/chat.md) | `chat` (`channels`, `channel`, `messages`, `members`, `followers`, `replies`, `reactions`, `send`, `reply`, `react`, `unreact`, `channel-create`, `dm`, `channel-update`, `channel-delete`, `message-update`, `message-delete`) |
| [references/export.md](references/export.md) | `export` (`user`, `team`, `roadmap`, `initiatives`, `docs`, `all`) |
