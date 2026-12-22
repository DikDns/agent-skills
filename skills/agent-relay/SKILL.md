---
name: agent-relay
description: Use when handing off work to a fresh session, relaying findings to another thread, or delegating a task to another agent.
---

# Agent relay

Save work state in shared memory and pass a tight brief so the next agent continues work right away without redoing discovery or reopening settled decisions.

## Steps

1. **Save shared memory handoff.**
   - Run `mem handoff <task> --summary "..." --check "..." --next "..."`. Reuse the existing `<task>` name when updating an active handoff.
   - Report whether the remote sync or push succeeded. Exclude secrets and raw transcripts.

2. **Write the relay brief.**
   Include these five parts in order:
   - **State.** What is done, what remains, the exact repo path, branch, worktree, HEAD commit, and whether local uncommitted edits exist.
   - **Locked decisions.** Choices already confirmed with the user so the next agent does not reopen them.
   - **Pointers.** Exact file paths, line ranges, ticket or PR URLs, and the last verification command with its observed result.
   - **Environment facts.** Practical setup facts that prevent wasted turns, such as using the `orca-cli` embedded browser when local or staging cookies are already signed in, naming required env vars without values, and noting active dev servers or ports.
   - **Next step and done condition.** The exact immediate action and the observable check that marks it finished.

3. **Deliver the brief.**
   - If the user asked to relay to another thread, delegate a task, or spawn another agent, send the brief through the user's configured agent tool, such as `claude-code`, `codex`, `agy-cli`, `orca-cli`, `open-code`, or `t3-code`. If the target tool or destination is unclear, ask before sending.
   - Otherwise, output the paste-ready brief directly.

## Completion criterion

`mem handoff` succeeded with sync status reported, and the relay brief includes all five sections with no secrets and exact verification paths.
