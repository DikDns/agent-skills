---
name: agent-relay
description: Use when handing off work to a fresh session, relaying findings to another thread, or delegating a task to another agent.
---

# Agent relay

Persist work state in shared memory and pass a tight, self-contained brief so the receiving agent continues immediately without redoing discovery or reopening settled decisions.

## Steps

1. **Save shared memory handoff.**
   - Run `mem handoff <task> --summary "..." --check "..." --next "..."` (reuse the existing `<task>` name when updating an active handoff).
   - Report whether the remote sync/push succeeded. Exclude secrets and raw transcripts.

2. **Write the relay brief.**
   Include these five parts in order:
   - **State.** What is done, what remains, and exact repo path, branch, worktree, and HEAD commit (plus whether local uncommitted edits exist).
   - **Locked decisions.** Choices already confirmed with the user so the next agent does not re-litigate them.
   - **Pointers.** Exact file paths, line ranges, ticket or PR URLs, and last verification command with its observed result.
   - **Environment facts.** Practical setup facts that prevent wasted turns (for example, use `orca-cli` embedded browser when local or staging cookies are already authenticated; name required env vars without values; note active dev servers or ports).
   - **Next step and done condition.** The exact immediate action and the observable check that marks it finished.

3. **Deliver the brief.**
   - If the user asked to relay to another thread or spawn a worker, send it via `orca-cli` or `orchestration`.
   - Otherwise, output the paste-ready brief directly.

## Completion criterion

`mem handoff` is recorded with sync status reported, and the relay brief contains all five sections with zero secrets and concrete verification paths.
