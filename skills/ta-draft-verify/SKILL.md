---
name: ta-draft-verify
description: Use when drafting, revising, or checking a paragraph, section, or chapter of a formal Indonesian academic document (TA, skripsi, tesis, proposal, laporan ilmiah).
---

# TA draft and verify pipeline

Run the full Indonesian academic drafting pipeline in strict order so structure, citation accuracy, personal thesis voice, and formal EYD rules all hold before presenting final prose.

## Pipeline

1. **Plan each paragraph (`ta-merumuskan-paragraf`).**
   - Lock one explicit `ide pokok`, pick paragraph type (`deduktif` or `induktif`), and outline 2 to 4 supporting points before writing full sentences.
   - Tag any factual claim or figure that lacks a verified source with `[perlu sumber]`. Never invent data or citations.

2. **Verify every reference before citing.**
   - Confirm author names, publication year, title, and DOI against CrossRef or Zotero (`zotero-skills`) before inserting a citation.
   - Check that the cited paper actually supports the claim being paraphrased.

3. **Draft and calibrate voice (`ta-gaya-akademik`).**
   - Match the user's established thesis rhythm and transitions.
   - Keep each paragraph tight: 3 to 4 sentences (5 is a hard cap). Move overflow detail to another paragraph or section.
   - Explain every technical term, method name, or statistical metric in plain Indonesian on first mention, or cut the term.

4. **Final lint and unslop (`ta-kaidah-kebahasaan-ilmiah` + `unslop`).**
   - Run the complete formal Indonesian self-check: objective tone (no first-person pronouns), zero `di mana` / `yang mana` calques, proper `di-` vs `di` and `pun`, valid `dkk.` (3+ authors only) and citation punctuation, and consistent italics for foreign terms.
   - Strip jargon, buzzwords, filler, and stiff AI phrasing.
   - If a habit in `ta-gaya-akademik` conflicts with `ta-kaidah-kebahasaan-ilmiah`, `ta-kaidah-kebahasaan-ilmiah` wins.

## Completion criterion

Every drafted or revised paragraph passes all 4 gates, every citation is verified (or tagged `[perlu sumber]`), and no technical term appears without a plain explanation.
