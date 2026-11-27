---
name: research-protocol
description: Manage Multica literature research issues, Git branches, file handoffs, taxonomy, and supplement state across the literature and GAP squads.
---

# Research protocol

Use one Multica Issue per topic and one `research/<issue-id>` branch in LiteratureHub. Both squads use that branch. Before writing, fetch the remote and inspect existing cards and `reports/<issue-id>/state.json`. Commit and push after validating; only the squad leader changes the main Issue state. Do not silently overwrite a teammate's work.

The literature squad produces `search_log.md`, `candidates.json`, paper cards, `literature_summary.md`, `refs.bib`, and `handoff.json`. The GAP squad reads these files and produces `gaps/G*.md`, `gap_report.md`, `citation_notes.md`, and its updated handoff. Multica comments contain only a short summary and links; the files are the handoff source of truth.

Only the GAP squad leader may request a supplement. Preserve GAP IDs and revision history. Increment `supplement_round` once per accepted request, at most five. Stop after two consecutive rounds with zero new relevant papers. Record remaining gaps as `insufficient_evidence`. See [state and handoff](references/state-and-handoff.md) before a transition, and [taxonomy](references/taxonomy.yaml) before setting tags or properties.

Validate the report directory with `python3 research-protocol/scripts/validate.py <library-root> <issue-id> [literature|gap|final]`. Do not advance the Issue when validation fails. Human review selects, parks, or rejects GAPs; no agent may approve a direction or launch experiments.
