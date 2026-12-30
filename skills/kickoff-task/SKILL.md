---
name: kickoff-task
description: Use when the user shares a ClickUp task link or task ID, or asks to start a new ticket before editing code.
---

# kickoff-task

Gather full ticket context, check it against the real codebase and API contracts, and resolve every gap with the user using `/grill-me` (or `/grill-with-docs` if the task is heavy) before editing any file. Ticket descriptions are often stale or incomplete.

## Steps

1. **Read the full ticket (`/clickup`).**
   - Fetch the task and full comment thread with `cup activity <id>` and child items with `cup subtasks <id>`.
   - List attachments with `cup attachments <id>` and inspect every image in the task description and comments with `cup attach-get <id> --all`. Never skip comment screenshots or mockups.

2. **Cross-check against code and docs.**
   - Read repository docs (`docs/`, `AGENTS.md`, `CLAUDE.md`, or equivalent) if present.
   - Check local or sibling API specs and collections (Bruno, OpenAPI, Postman, schema files) for exact permission enums, endpoint paths, and payload shapes.
   - For any referenced peer commit or PR, read the actual diff with `git show` or `git diff`. Never infer behavior from commit titles alone.
   - Inspect the closest existing feature in the repo to match local naming, structure, and conventions.

3. **Report mismatches.**
   - List every mismatch between the ticket description, comment thread, screenshots, API docs, and current codebase.

4. **Clarify before coding (`/grilling` / `/grill-me`).**
   - Ask short, concrete questions for every ambiguity, mismatch, or unconfirmed edge case.
   - Stop here until the user confirms scope. Do not edit code or invent fallback behavior during kickoff.

## Completion criterion

You read all ticket comments and images, checked repo docs and API contracts, listed every mismatch, and got user answers to all open questions before the first code edit.

## Common mistakes

| Mistake | Fix |
|---|---|
| Reading only `cup task <id>` | Always run `cup activity <id>`, `cup subtasks <id>`, and download attached images |
| Trusting ticket copy over current code | Compare against actual source files and API specs, then report conflicts |
| Reading only commit messages for peer work | Inspect the actual diff with `git show` |
| Starting edits while edge cases remain unclear | Finish the clarifying questions first |
