---
name: discord
description: Use when reading, sending, replying, reacting, managing threads or forum posts, or checking messages and channels via the Discord REST API.
---

# Discord REST API

Communicate on Discord using the REST v10 API (`https://discord.com/api/v10`) with `curl` or Python stdlib (`urllib.request` / `http.client`). No bundled scripts are required.

## Authentication and environment

- Read the token from `DISCORD_TOKEN` in the environment. Never print, echo, log, or hardcode the token value.
- User token (default): send header `Authorization: $DISCORD_TOKEN` with no prefix.
- Bot token: send header `Authorization: Bot $DISCORD_TOKEN` only when the user specifies a bot token or `DISCORD_TOKEN_TYPE=bot` is set.
- Optional defaults: `DISCORD_FORUM_CHANNEL_ID` and `DISCORD_FORUM_TAG_ID` for PR forum posts.
- Strip `DISCORD_TOKEN` from child processes that do not call Discord (for example `gh`).

## Safety rules

1. **Confirm before writing.** Preview the target channel or user and exact message body before any `POST`, `PATCH`, or `DELETE` call. A user prompt that names both the target and message (or explicitly says to post/archive a specific PR or thread) counts as authorization.
2. **Prevent accidental pings.** Include `"allowed_mentions": {"parse": []}` on every message payload unless the user explicitly asks to mention someone (then pass explicit `"allowed_mentions": {"users": ["<id>"]}`).
3. **Never blindly retry writes.** After a timeout or 5xx error on `POST`, `PATCH`, or `DELETE`, read the channel or forum first to check whether the write already landed.
4. **Respect rate limits.** On HTTP 429, read `retry_after` from the JSON response body and wait before retrying.

## Endpoint quick reference

Base URL: `https://discord.com/api/v10`

| Action | Method and path | Key fields |
|---|---|---|
| Current account | `GET /users/@me` | Returns authenticated user ID and username |
| List servers | `GET /users/@me/guilds` | Returns guild IDs and names |
| List server channels | `GET /guilds/{guild_id}/channels` | Channel `type`: `0` text, `15` forum, `11` public thread |
| Read messages | `GET /channels/{channel_id}/messages?limit=20` | Supports `before`, `after`, `around` |
| Read single message (user token) | `GET /channels/{channel_id}/messages?around={msg_id}&limit=1` | Direct `GET .../messages/{msg_id}` fails with user tokens |
| Send message | `POST /channels/{channel_id}/messages` | `{"content": "...", "allowed_mentions": {"parse": []}}` |
| Reply to message | `POST /channels/{channel_id}/messages` | Add `"message_reference": {"message_id": "<id>"}` |
| Edit message | `PATCH /channels/{channel_id}/messages/{msg_id}` | `{"content": "..."}` |
| Delete message | `DELETE /channels/{channel_id}/messages/{msg_id}` | No body |
| Add reaction | `PUT /channels/{channel_id}/messages/{msg_id}/reactions/{url_encoded_emoji}/@me` | Empty body, `Content-Length: 0` |
| Open DM channel | `POST /users/@me/channels` | `{"recipient_id": "<user_id>"}` returns DM `id` |
| List active guild threads | `GET /guilds/{guild_id}/threads/active` | Active threads across the server |
| Create forum post | `POST /channels/{forum_id}/threads?use_nested_fields=true` | `name` (<=100 chars), `message`, optional `applied_tags` |
| Archive or rename thread | `PATCH /channels/{thread_id}` | `{"archived": true}` or `{"name": "..."}` |

## Request pattern

Use Python stdlib to build JSON cleanly without shell-quoting bugs:

```bash
python3 - <<'EOF'
import json, os, urllib.request

token = os.environ["DISCORD_TOKEN"]
channel_id = "CHANNEL_ID"
payload = {
    "content": "Message text",
    "allowed_mentions": {"parse": []},
}
req = urllib.request.Request(
    f"https://discord.com/api/v10/channels/{channel_id}/messages",
    data=json.dumps(payload).encode(),
    headers={"Authorization": token, "Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=15) as resp:
    data = json.loads(resp.read())
    print(data["id"])
EOF
```

## GitHub PR forum workflow

When posting or archiving a GitHub PR in a configured Discord Forum (`DISCORD_FORUM_CHANNEL_ID`):

1. **Post an open PR.** Run `gh pr view <number-or-url> --json state,title,url` (omit `<number-or-url>` for the current branch). Verify `state == "OPEN"`. Show the PR title and URL for preview, or post directly if authorized. Send `POST /channels/$DISCORD_FORUM_CHANNEL_ID/threads?use_nested_fields=true` with `name` truncated to 100 chars, `message.content` set to the PR URL (plus any requested note or mention), and `applied_tags: ["$DISCORD_FORUM_TAG_ID"]` when `DISCORD_FORUM_TAG_ID` is set. Print `https://discord.com/channels/{guild_id}/{id}`.
2. **Archive a merged PR thread.** Fetch `GET /channels/{thread_id}` and verify `parent_id == $DISCORD_FORUM_CHANNEL_ID` and `type == 11`. Read the starter message via `GET /channels/{thread_id}/messages?around={thread_id}&limit=1`, extract the GitHub PR URL, check `gh pr view <url> --json state` (with `DISCORD_TOKEN` removed from env), and send `PATCH /channels/{thread_id}` with `{"archived": true}` only when state is `MERGED` and the user asked to archive.
