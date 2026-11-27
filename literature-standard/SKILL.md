---
name: literature-standard
description: Search, screen, read, cite, and synthesize computer science papers into reusable global cards and issue-specific literature reports.
---

# Literature standard

Start with the topic, constraints, date range, and existing global paper index. Search multiple relevant sources: arXiv, Semantic Scholar, OpenAlex, DBLP, OpenReview, ACL Anthology, and Crossref as appropriate. Log source, query, date, result count, and retrieval limits. Do not claim comprehensive coverage without evidence. Prefer source APIs or accessible official pages; MCP is optional.

Deduplicate by DOI and arXiv ID; link a preprint to its published version. Screen each candidate as `must_read`, `possible`, or `excluded`, recording a reason. Fully read `must_read` papers where text is accessible; capture method, data, baselines, metrics, ablations, limitations, and exact supporting locations. For `possible`, use abstract and metadata only. Excluded papers get no card. Mark inaccessible full text explicitly.

Maintain one global card per paper under `papers/`; keep issue-specific relevance and judgment in `reports/<issue-id>/`. Never turn an abstract into a claimed full-text analysis. Verify citation metadata against a publisher, DOI registry, arXiv, or official venue record; record unresolved details. Use [card and search fields](references/evidence.md) and the templates. Produce a synthesis that compares methods and evidence, identifies disagreement and gaps, and links every nontrivial factual claim to a card or primary source.
