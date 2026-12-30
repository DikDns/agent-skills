---
name: capture-evidence
description: Use when collecting proof of a UI, endpoint, or behavior change, including screenshots, screen recordings, Bruno or Postman captures, or a multi-scenario evidence doc for an MR, PR, ClickUp ticket, or bug report.
---

# capture-evidence

Collect visual proof that a UI, endpoint, or behavior change works as intended. Always prefer screenshots or short screen recordings over raw CLI logs, code blocks, or machine test output.

## Steps

1. **Pick the proof type from what changed.**
   - **UI changes.** Capture before and after screenshots of the affected view, or a short screen recording for interactive flows, transitions, or multi-step states.
   - **Endpoint changes.** Capture a screenshot from Bruno, Postman, or the browser DevTools Network tab showing the method, URL, status badge, and formatted response. Fall back to trimmed `curl` or test output only when no API client or browser view is available.
   - **Behavior changes.** Screenshot or record the visible result that proves the new behavior and rules out the old bug. Use trimmed command output only for non-visual CLI or backend changes.

2. **Capture visual proof.**
   - Use `cap-cli` for screenshots or screen recordings (studio mode).
   - Use the `/orca-cli` embedded browser when local or staging login cookies are already signed in.
   - Use `/orca-computer-use` for native app screenshots or recordings.
   - Use `/agent-browser` or Playwright when you need a clean session, repeatable steps, or video recording.
   - Use `hyperframes` only when the user explicitly asks for a polished demo, release highlight, or stakeholder walkthrough, not for routine MR or QA proof.
   - Frame the changed component or response clearly so reviewers spot the change without hunting through full-page noise.
   - Name files with the state they show, such as `before-filter.png`, `after-filter.png`, or `checkout-flow.mp4`.

3. **Sanitize before sharing.**
   - Redact authorization headers, tokens, cookies, API keys, passwords, and personal user data from screenshots, recordings, and response payloads.
   - When text output is unavoidable, trim noisy logs and large JSON bodies down to the status and fields that prove the change.

4. **Package the evidence.**
   - **1 to 4 scenarios.** Return ready-to-paste Markdown bullets listing each captured image or video path with a one-line caption explaining what it proves.
   - **5 or more scenarios or QA matrices.** Always ask whether to use collapsible Markdown sections or put each scenario with its matching screenshots or recordings into a separate Google Doc (`gog-docs`) linked in `## Evidences` with a brief list of covered scenarios.

## Completion criterion

Every changed UI state, endpoint, or behavior has visual proof (or trimmed text output when no visual tool applies), all secrets and personal data are redacted, and the result is packaged inline for 1 to 4 scenarios or, per the user's choice, in collapsible Markdown or a linked Google Doc for 5 or more scenarios.

## Common mistakes

| Mistake | Fix |
|---|---|
| Pasting raw `curl` blocks or test logs for UI or endpoint changes | Capture a browser, Bruno, Postman, or DevTools screenshot instead |
| Dumping 8+ screenshots into one MR description | Ask whether to use collapsible Markdown or organize multi-scenario proof in a Google Doc linked in `## Evidences` |
| Rendering a HyperFrames video for routine MR review | Record the actual running app; save HyperFrames for demos when asked |
| Leaving auth headers, tokens, cookies, or emails visible in captures | Redact headers and sensitive fields before saving screenshots or clips |
| Opening a fresh unauthenticated browser on a cookie-gated app | Use the `/orca-cli` embedded browser when cookies are already signed in |
