# Validation record

Windows, December 10, 2026. Checks performed by Codex on the published-source version.

## Automated suite

Command: `python -m unittest discover -s tests -v`

12 tests cover BM25 and cosine TF-IDF against hand calculations; empty and unknown queries; Unicode case folding; deterministic ties; repeated-query behavior; b=0 length behavior; precision/nDCG calculations; invalid inputs; Markdown/text imports; all 18 judged queries; source text hashes, IDs, revisions and CC BY-SA licenses; and HTTP input handling/path restrictions.

## Reproducible evaluation

Command: `python evaluate.py`

20 published Wikipedia leads, 18 queries, k=3. BM25 Precision@3 0.4444444444, nDCG@3 0.9593821701. TF-IDF Precision@3 0.4444444444, nDCG@3 0.9573788608. The JSON/CSV contains all query-level results. Frozen source text and hashes are bundled; no network call is needed for this run.

## Browser check scope

Chrome checks passed: the app showed 20 sections and 984 terms; PageRank ranked first for `PageRank link importance`; result cards displayed contributor credit, CC BY-SA 4.0, and frozen revision links; the references page listed all 20 articles with contributor histories. Expanding a result showed its full text and term breakdown. `photosynthesis` returned no matches. Selecting three results and searching `query expansion synonyms spelling` showed three hits per method.

## Limits

No independent judgments, human user study, real lecture-notes benchmark, large-corpus benchmark, or mobile-device test was performed. Mathematical notation may flatten during text extraction; source links preserve access to the formatted article.
