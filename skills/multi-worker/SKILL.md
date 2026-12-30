---
name: multi-worker
description: 'Use when the user says "multi worker" or "multi-worker", or asks to run 2 to 3 parallel agents or providers on the same task across separate Orca worktrees.'
---

# multi-worker

Spawn 2 to 3 independent agents across different providers or models in separate top-level Orca worktrees to implement the same small task in parallel, run a read-only peer-discussion phase until they align, and leave every initial worktree untouched for review in Orca IDE's worktree diff viewer.

## Steps

1. **Gate scope and git base.**
   - Proceed directly for small, well-scoped tasks (about 1 to 4 files with a clear spec). Pause and ask the user to confirm token cost before spawning if the task touches 5 or more files, crosses multiple modules or layers, involves migrations, or has unresolved spec questions.
   - Check `git status --short`. If the current workspace has uncommitted edits, pause and ask whether to commit, stash, or branch from `HEAD` without those edits.
   - Pick one shared base commit or branch (`--base-branch`) and resolve the repo ID with `orca repo list --json` so every worktree starts from the exact same commit.

2. **Choose 2 to 3 providers or models.**
   - Resolve the Orca executable via `/orca-cli` and run `ORCA agent installed --json`.
   - Default to 2 to 3 distinct providers (for example, Neon, Opus, and Astra). Use distinct `--agent` harnesses when multiple are installed (`claude`, `codex`, `antigravity`, etc.); when only one harness is installed, use distinct `--model` picks under that harness (`--effort` requires `--model`).
   - Ask the user only when a requested provider is unavailable or when they want a custom lineup.

3. **Phase 1: Launch isolated top-level workers (`/orca-cli`, `/orchestration`).**
   - Write each worker's spec to a file and pass `--spec-file` so Markdown and backticks need no shell escaping. Do not run `mem handoff`.
   - Launch all 2 to 3 workers in parallel from one shell command (separate `.out` and `.err` receipt files, collecting each exit code):

     ```sh
     ORCA orchestration worker-start --environment local \
       --worktree new-top-level --repo id:<repoId> --base-branch <ref> \
       --name <short-name> --agent <agent> [--model <id> --effort <level>] \
       --keep-open --spec-file <path> --json
     ```

   - In each Phase 1 spec, require the worker to implement and verify the task independently in its own top-level worktree, never push or touch other worktrees, and finish with `worker_done` listing its approach summary, modified files, check results, and any doubts.
   - End your turn after launching. Orca wakes you on `worker_done`, `question`, or `escalation`; never poll.
   - If a worker fails or escalates, inspect it with `worker-show`. If 2 or more workers succeeded, continue to Phase 2 with the healthy workers and note the failed worker in the final report. If fewer than 2 succeeded, pause and ask the user before retrying.

4. **Phase 2: Run read-only peer discussion until alignment.**
   - Once all Phase 1 workers settle, reopen each healthy worker with `ORCA orchestration send --to dispatch:<id> --subject 'Peer discussion (read-only)' --body-file <path>` containing every peer's worktree path, branch, Phase 1 summary, and live peer handle.
   - Instruct the workers to inspect peers' diffs read-only and discuss their findings directly via Orca mail (`orchestration send` and `reply`) for up to 6 back-and-forth exchanges (allowing more than 3 rounds when needed) until all workers agree. Skip empty acknowledgements or thanks.
   - **Hard freeze rule.** Workers must not edit any file in their own worktree or any peer's worktree during or after Phase 2. Every initial implementation stays frozen for Orca IDE's worktree diff viewer.
   - End your turn and wait for each worker's Phase 2 `worker_done` reporting the agreed findings or any remaining split after 6 exchanges.

5. **Report and stop (`/orca-chat-visuals`).**
   - Prefer rendering the side-by-side comparison as an Orca inline chat visual (`/orca-chat-visuals`) when available; otherwise fall back to a concise Markdown table.
   - Cover each worktree name, branch, provider/model, diff stat, check results, peer-discussion consensus or unresolved disagreements, and any failed worker note.
   - Leave every worktree intact for the user to inspect in Orca IDE's worktree diff viewer. Only adopt a winner, combine changes, or remove losing worktrees if the user asks afterward.

## Completion criterion

All healthy workers finished Phase 1 in separate top-level worktrees from the same base commit and completed Phase 2 read-only peer discussion (up to 6 exchanges or consensus) with zero post-Phase-1 file edits, and the user received the side-by-side comparison report with every worktree left untouched.
