---
name: discord-pr-forum
description: Post or preview a GitHub PR announcement in a Discord Forum under the user's account, or check and archive a Forum thread after its linked PR merges.
---

# GitHub PRs in a Discord Forum

Use the configured Forum channel. The launcher environment supplies `DISCORD_TOKEN` and `DISCORD_FORUM_CHANNEL_ID`. Set `DISCORD_FORUM_TAG_ID` when the Forum requires a tag. Keep the token in the environment.

## Post an open PR

1. Resolve the requested PR with `gh pr view <number-or-url> --json state,title,url`. Use `gh pr view --json state,title,url` for the current branch. Use the repository specified by the user when a PR number alone is ambiguous.
2. For a preview, show the PR title and link. Send only when the user has authorized posting that PR to the configured channel. A clear request to post it is authorization.
3. Pass the PR JSON to `python3 <skill-directory>/scripts/post.py` on stdin. The script posts the title and URL for an open PR and prints the resulting Discord thread link or ID.

Each successful send creates a new thread. If the send times out or Discord returns a server error, check the Forum for the PR before retrying.

## Archive a merged PR thread

Run `python3 <skill-directory>/scripts/archive.py <thread-id>` to check an active thread's linked PR. Add `--apply` when the user asks to close or archive the thread. The script checks that the thread is in the configured Forum, reads the PR link from the starter message, and requests archival only when GitHub returns `MERGED`.
