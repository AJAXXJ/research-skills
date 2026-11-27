# State and handoff

`state.json` owns the durable supplement counter. `supplement_round` is 0 initially. `zero_new_streak` counts consecutive completed supplement rounds with `new_relevant_count == 0`. A request is allowed only when `supplement_round < 5` and `zero_new_streak < 2`. The GAP leader writes a request with GAP IDs, unresolved questions, suggested queries, and expected evidence. The literature leader completes it, records the new relevant count and sources, then returns to GAP. If a run is interrupted, reconcile the branch and state before retrying; never increment twice for the same request ID.

`handoff.json` contains the Issue ID, branch, stage, source commit, required artifacts, and checks. Update it only after the files exist. Stage values: `literature`, `gap`, `review`. `review` means ready for human review, not approved. Every handoff must reference the exact source commit (or state `pending_commit` before committing, then replace it).

On approval, merge validated cards and reports to main. If concurrent branches introduce the same DOI or arXiv ID, merge card content by stable paper ID, reconcile index and BibTeX deliberately, and rerun validation. Do not copy the whole library into an experiment project; export only selected GAP context and source commit.
