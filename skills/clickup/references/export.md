# Export and archiving

Export ClickUp tasks and docs to a local lossless archive (JSON + Markdown) for knowledge transfer or off-boarding.

## Command

```bash
cup export user|team|roadmap|initiatives|docs|all ... [--out dir] [--dry-run] [--item-id n] [--yes]
```

## Behavior and gotchas

- **Layout.** Each task is stored once (`tasks/<id>/task.json`, `task.md`, comments, and attachments); each exported scope adds an index.
- **Composable and resumable.** Multiple slices compose into the same `--out` directory, shared tasks are fetched once, and re-runs skip already exported items.
- **`--item-id`.** Initiative `custom_item_id` (team convention; discover IDs with `cup task-types`).
- **Workspace-wide exports.** `cup export all` refuses to run non-interactively without `--yes`. Always run `--dry-run` first to check counts and estimated time.
- **UI-only items.** Whiteboards, dashboards, and automations have no ClickUp API and must be exported manually from the UI.

## Examples

```bash
cup export user me --out ./archive                           # my tasks, including closed + archived
cup export team "Atlas" --out ./archive                      # every list in a space
cup export roadmap <listId> --item-id 1004 --out ./archive   # initiatives grouped with subtask trees
cup export docs --out ./archive                              # every doc as Markdown page trees
cup export all --dry-run                                     # plan: counts and estimated time
cup export all --yes --out ./archive                         # whole workspace (long-running)
```
