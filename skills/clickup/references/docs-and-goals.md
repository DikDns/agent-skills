# Docs and goals

## Docs

| Command | What it does |
| --- | --- |
| `cup docs [query]` | List workspace docs (optionally filter by name) |
| `cup doc <docId> [pageId]` | Show doc metadata and page tree, or a specific page |
| `cup doc-pages <docId>` | List all pages in a doc with content |
| `cup doc-create <title> [-c content]` | Create a doc (root page is named after the title; `-c` writes its Markdown content) |
| `cup doc-page-create <docId> <name> [-c content\|--content-file path] [--parent-page pageId]` | Create a doc page (`--content-file` reads Markdown from a file or `-` for stdin) |
| `cup doc-page-edit <docId> <pageId> [--name text] [-c content\|--content-file path]` | Edit a doc page (`--content-file` reads Markdown from a file or `-` for stdin) |
| `cup doc-page-delete <docId> <pageId>` | Delete a single doc page |
| `cup doc-delete <docId>` | Not supported (ClickUp has no delete-Doc API; returns HTTP 405 and fails fast). Delete whole Docs in the UI |

## Goals and key results

| Command | What it does |
| --- | --- |
| `cup goals` | List workspace goals with progress |
| `cup goal-create <name> [-d desc] [--color hex]` | Create a goal |
| `cup goal-update <goalId> [-n name] [-d desc] [--color hex]` | Update a goal |
| `cup goal-delete <goalId>` | Delete a goal |
| `cup key-results <goalId>` | List key results for a goal |
| `cup key-result-create <goalId> <name> [--type t] [--target n]` | Create a key result |
| `cup key-result-update <keyResultId> [--progress n] [--note text]` | Update a key result |
| `cup key-result-delete <keyResultId>` | Delete a key result |

## Examples

```bash
# Docs
cup docs "design"
cup doc <docId> <pageId>
cup doc-create "Architecture Notes" -c "# Draft"
cup doc-page-create <docId> "Section" --parent-page <pageId>
cup doc-page-edit <docId> <pageId> -c "# Updated"

# Goals and key results
cup goals
cup goal-create "Ship v2" -d "Release version 2"
cup key-results g123
cup key-result-create g123 "API coverage" --type percentage --target 80
cup key-result-update kr456 --progress 60 --note "On track"
```
