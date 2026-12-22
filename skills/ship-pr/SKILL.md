---
name: ship-pr
description: Use when ready to commit changes, draft a PR title and description, open a pull request, or announce a PR after implementation is verified.
---

# Ship PR

Ship verified work cleanly: intent-only commit, plain-English `unslop` PR description, visual evidence for UI changes, and optional Discord or ClickUp updates.

## Steps

1. **Verify and commit (`caveman-commit`).**
   - Confirm tests/checks pass and inspect `git status` and `git diff <base>...HEAD --stat`.
   - Stage only intended files and write a concise Conventional Commit message focused on intent.

2. **Capture UI evidence (when UI changed).**
   - Inspect the rendered page and capture before/after screenshots or layout verification.
   - Prefer `orca-cli` embedded browser when local or staging login cookies are already authenticated.

3. **Draft PR title and body (`unslop`).**
   - Follow this exact body shape:

```markdown
## Summary
- Plain-English bullet explaining what changed and why.
- Second bullet if needed (2 to 5 bullets total).

## Evidences
- Attached screenshots, recordings, or concise check results.
```

   - Write `## Summary` in plain English for a human reviewer. Keep file paths, function names, code citations, and AI buzzwords out of the summary.
   - Keep `## Evidences` concrete. Omit it only if the user explicitly asks for a text-only PR with no evidence.

4. **Open the pull request.**
   - Push the branch and create the PR with `gh pr create --title "..." --body "..."`.
   - If the user asked for a draft or preview first, show the title and body before running `gh pr create`.

5. **Follow-up announcements (optional).**
   - Ask before announcing unless the user already requested it in this turn.
   - Post the open PR via `discord` (include any requested `cc:` or mention).
   - Update status or add the PR link on the ticket via `clickup`.

## Completion criterion

Commit is pushed, PR is opened with an `unslop` `## Summary` and `## Evidences` body, PR URL is returned, and requested Discord or ClickUp updates are completed.
