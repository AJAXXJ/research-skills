# Evidence fields

Candidate: stable ID, title, authors, year, DOI/arXiv ID, URL, venue/version, query provenance, tier, screening reason. A global card states source identity, version relation, objective, method, datasets, baselines, metrics, results with table/section references, limitations, and verification status. Separate reported results from the researcher's inference. `paper_id` uses `doi-<normalized-doi>` when a DOI exists, otherwise `arxiv-<id>`; a later DOI should add an alias rather than silently duplicate the card.

Search log: UTC timestamp, source, exact query, filters, result count, retrieval URL/API, error or coverage limitation. Store issue relevance and why a paper matters in `candidates.json` and `literature_summary.md`, not in the global card.
