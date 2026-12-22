---
name: task-kickoff
description: Use when the user shares a ClickUp task link or task ID, or asks to start a new ticket before editing code.
---

# Task kickoff

Gather full ticket context, cross-check it against the real codebase and API contracts, and resolve every gap with the user before editing any file. Ticket descriptions are frequently stale or incomplete.

## Steps

1. **Pull full ticket truth (`clickup`).**
   - Fetch the task and full comment thread with `cup activity <id>` and child items with `cup subtasks <id>`.
   - List attachments with `cup attachments <id>` and inspect every image in the task description and comments (`cup attach-get <id> --all`). Never skip comment screenshots or mockups.

2. **Cross-check against code and docs.**
   - Read repository docs (`docs/`, `AGENTS.md`, `CLAUDE.md`, or equivalent) if present.
   - Check local or sibling API specs and collections (Bruno, OpenAPI, Postman, schema files) for exact permission enums, endpoint paths, and payload shapes.
   - For any referenced peer commit or PR, read the actual diff (`git show` / `git diff`). Never infer behavior from commit titles alone.
   - Inspect the closest existing feature in the repo to match local naming, structure, and conventions.

3. **Report discrepancies.**
   - List every mismatch between the ticket description, comment thread, screenshots, API docs, and current codebase.

4. **Clarify before coding (`grilling` / `grill-me`).**
   - Ask concise, concrete questions for every ambiguity, discrepancy, or unconfirmed edge case.
   - Stop here until the user confirms scope. Do not edit code or invent fallback behavior during kickoff.

## Completion criterion

Ticket comments and images are read, repo docs and API contracts are verified, every discrepancy is listed, and all open questions are answered by the user before the first code edit.

## Common mistakes

| Mistake | Fix |
|---|---|
| Reading only `cup task <id>` | Always run `cup activity <id>`, `cup subtasks <id>`, and download attached images |
| Trusting ticket copy over current code | Compare against actual source files and API specs, then report conflicts |
| Reading only commit messages for peer work | Inspect the actual diff with `git show` |
| Starting edits while edge cases remain unclear | Finish the clarifying questions first |
