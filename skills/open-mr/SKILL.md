---
name: open-mr
description: Use when ready to commit changes, draft a merge request or GitHub pull request title and description, open an MR or PR, or announce it after implementation is verified.
---

# Open MR

Commit verified work by intent, gather proof via `/capture-evidence` for UI, endpoint, or behavior changes, open a plain-English `/unslop` merge request (pull request on GitHub), and send optional channel or ClickUp updates.

## Steps

1. **Verify and commit (`/caveman-commit`).**
   - Confirm tests and checks pass, then inspect `git status` and `git diff <base>...HEAD --stat`.
   - Stage only intended files and write a Conventional Commit message focused on intent.
   - Prefer a single-line commit message. When changes span more than 3 scopes, add a multi-line body using short bullet points.

2. **Capture evidence (`/capture-evidence`).**
   - Run `/capture-evidence` when the change touches UI, endpoints, or observable behavior.
   - Skip this step only if the user explicitly asks for a text-only MR with no evidence.

3. **Draft MR title and body (`/unslop`).**
   - Check the current repo first for a GitLab MR template (`.gitlab/merge_request_templates/`) or GitHub PR template (`.github/pull_request_template.md`, `.github/PULL_REQUEST_TEMPLATE.md`, or `.github/PULL_REQUEST_TEMPLATE/`).
   - When a repo template exists, always follow its exact sections, headings, and checklist. If multiple templates exist, pick the one matching the change or ask the user.
   - Only when the repo has no MR or PR template, use this fallback body shape:

     ```markdown
     ## Summary
     - Plain-English bullet explaining what changed and why.
     - Second bullet if needed (2 to 5 bullets total).

     ## Evidences
     - Attached screenshots, recordings, or linked evidence doc.
     ```

   - Write the summary or description in plain English. Keep file paths, function names, code citations, and AI buzzwords out of the summary.
   - Keep evidence concrete. Omit it only if the user explicitly asks for a text-only MR with no evidence.
   - End every MR/PR body with the left-aligned SVG signature from `https://agent-signature.vercel.app/api/sig` naming the active model (with version) and thinking effort (URL-encode `model` and `effort`; omit `effort` when not applicable):
     - **GitHub PRs:**

       ```markdown
       ---
       <p align="left">
         <picture>
           <source media="(prefers-color-scheme: dark)" srcset="https://agent-signature.vercel.app/api/sig?model=<Model>&effort=<effort>&theme=dark">
           <source media="(prefers-color-scheme: light)" srcset="https://agent-signature.vercel.app/api/sig?model=<Model>&effort=<effort>&theme=light">
           <img alt="shipped with <Model Name & Version> · <thinking effort>" src="https://agent-signature.vercel.app/api/sig?model=<Model>&effort=<effort>&theme=auto">
         </picture>
       </p>
       ```

     - **GitLab MRs:**

       ```markdown
       ---
       <img alt="shipped with <Model Name & Version> · <thinking effort>" src="https://agent-signature.vercel.app/api/sig?model=<Model>&effort=<effort>&theme=auto">
       ```

4. **Open the merge request.**
   - Push the branch and create the request using the repo's CLI:
     - GitLab: `glab mr create --title "..." --description "..."`
     - GitHub: `gh pr create --title "..." --body "..."`
   - If the user asked for a draft or preview first, show the title and body before running the CLI.

5. **Send optional follow-up announcements.**
   - Ask before announcing unless the user already requested it in this turn.
   - Post the open MR to the requested communication channel, such as `/discord`, Slack, or another configured channel, including any requested `cc:` or mention.
   - Update status or add the MR link on the ticket via `/clickup`.

## Completion criterion

The branch is pushed, the MR (or PR on GitHub) is open using the repo's template (or the default `## Summary` and `## Evidences` fallback) with `/unslop` prose, the user has the MR URL, and any requested communication channel or ClickUp updates are done.
