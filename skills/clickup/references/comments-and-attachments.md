# Comments, replies, and attachments

## Comment commands

| Command | What it does |
| --- | --- |
| `cup comments <id>` | List comments on a task |
| `cup comment <id> -m text\|--message-file path [--notify-all] [--mention user]` | Post a task comment |
| `cup comment-edit <commentId> -m text\|--message-file path [--resolved] [--unresolved] [--mention user]` | Edit a comment or toggle resolved state |
| `cup comment-delete <commentId>` | Delete a comment by ID |
| `cup comment-delete --task <taskId> --mine [--match text]` | Delete one of your comments on a task |
| `cup replies <commentId>` | List threaded replies on a comment |
| `cup reply <commentId> -m text\|--message-file path [--notify-all] [--mention user]` | Reply to a comment |
| `cup list-comments <listId>` | List comments on a list |
| `cup list-comment <listId> -m text [--notify-all] [--mention user]` | Post a comment on a list |
| `cup view-comments <viewId>` | List comments on a view |
| `cup view-comment <viewId> -m text [--notify-all] [--mention user]` | Post a comment on a view |

## Attachment commands

| Command | What it does |
| --- | --- |
| `cup attachments <taskId>` | List attachments on a task (name, size, URL) |
| `cup attach <taskId> <filePath>` | Upload a file attachment to a task |
| `cup attach-get <taskId> [idOrTitle] [-o\|--output path] [--all] [--dir d] [--force]` | Download task attachment(s). Without a selector, downloads a single attachment; multiple attachments require a selector or `--all`. Saves to the attachment's filename by default |

## Conventions

- **Rich text and multiline.** Comment Markdown is auto-converted to ClickUp rich text. For multiline comments, use `--message-file <path>` (or `-` for stdin) or a quoted heredoc `"$(cat <<'EOF' ... EOF)"`. Avoid splitting `$'...'` with `'\''`.
- **`--mention <user>`.** Triggers a real ClickUp @mention notification. Accepts user ID, email, username, or `me` (repeatable). Use `<@userId>` inline in `-m` for mid-sentence mentions; bare `@Name` is not parsed. Supported on `comment`, `reply`, `comment-edit`, `list-comment`, and `view-comment`.
- **Links.** Bare URLs (`https://...`) and Markdown links (`[text](url)`) render as clickable links. Unfurled preview cards are web-UI only.

## Examples

```bash
cup comments abc123def
cup comment abc123def -m "Completed in PR #42"
cup comment abc123def -m "## Results\n\n**Passed**: 15/15\n- Unit tests\n- Integration"
cup comment abc123def --message-file /tmp/comment.md --mention me
cup attachments abc123def
cup attach abc123def ./screenshot.png
cup attach-get abc123def --all --dir /tmp/ticket-assets
```
