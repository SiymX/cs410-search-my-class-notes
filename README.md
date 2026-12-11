# Search My Class Notes

A small local search tool for lecture notes. Type a query and see BM25 and cosine TF-IDF results side by side, with matching words, source sections, and a breakdown of each score.

CS 410 final project · Khandakar Sayeem (`ksayeem2`) · Individual project

## Run it

Requires **Python 3.10 or later**. No packages, API keys, accounts, Java, or model downloads are needed. Windows, macOS, and Linux are supported by the Python standard library; this copy was tested on Windows.

From the project folder:

```sh
python app.py
```

Open **http://127.0.0.1:8765** in your browser. On Windows, `py app.py` also works when the Python launcher is installed. Stop the server with Ctrl+C in the terminal. If the port is busy, run `python app.py --port 8766` and open that port instead. The server listens only on your own computer.

Try `PageRank link importance`, `query document vectors`, and `Laplace smoothing zero counts`. Expand a result to read the full section and the score contributed by each query term. The numbers from BM25 and TF-IDF use different scales: compare order, not raw scores between columns.

## Search your own notes

Put UTF-8 `.txt` and `.md` files in a folder, then run:

```sh
python app.py --corpus "path/to/my-notes"
```

Subfolders are included. Each plain text file becomes one document. Each Markdown heading starts a new section; empty sections are skipped. Source paths are shown relative to the supplied folder. Changes to notes are picked up when the server restarts. PDF and Word imports are not implemented; export them to UTF-8 text first.

You can also supply a JSON array:

```json
[
  {"id":"lecture1-conditional", "title":"Conditional probability", "text":"P(A given B) = P(A and B) / P(B).", "source":"lecture1.md"}
]
```

IDs must be unique, and `id`, `title`, and `text` must be nonempty strings. The `source` field is optional. Use `python app.py --corpus notes.json` to load the file. No notes are sent to an external API. Anyone who can use your computer can see the local page, so stop the server when finished.

## Terminal search

```sh
python app.py --query "PageRank link importance" --method bm25 --k 3
python app.py --query "PageRank link importance" --method tfidf --k 3
```

To change the BM25 settings, use `--k1 1.2 --b 0.75`. Changing settings affects both the terminal and browser search. The evaluation script uses the documented default settings.

## Reproduce the evaluation

```sh
python evaluate.py
python -m unittest discover -s tests -v
```

The evaluation writes `results/evaluation.json`, `results/per_query.csv`, and `results/REPORT.md`. The default run uses **20 published article leads, 18 queries, and k=3**. Actual measured means:

| Method | Precision@3 | nDCG@3 |
|---|---:|---:|
| BM25 | 0.4444 | 0.9594 |
| Cosine TF-IDF | 0.4444 | 0.9574 |

The default text is **published Wikipedia article lead text about information retrieval and related CS410 topics**. The prose was fetched, not generated or rewritten. Each result credits Wikipedia contributors and links to its frozen source revision. [REFERENCES.md](REFERENCES.md) lists all 20 articles, contributor-history links, retrieval date, and CC BY-SA 4.0 reuse terms. `data/sources.json` records text hashes and revisions. These are reference readings, not instructor-provided or personal lecture notes.

Queries, relevance judgments, implementation, and documentation were created with Codex assistance. The labels have not been independently assessed; see `data/JUDGMENTS.md`. This is a small reference-text evaluation, not a benchmark of the student's own notes. The previous generated corpus was removed and its results replaced. Search and evaluation work offline using the committed source snapshot. Only the optional `python import_sources.py` refresh command requires a network connection; a refresh may change text and rankings.

For another collection, create matching judgments and run:

```sh
python evaluate.py --corpus notes.json --queries my_queries.json --k 3 --output results-custom
```

Query file format:

```json
[
  {"id":"q1", "query":"conditional probability", "relevance":{"lecture1-conditional":2}}
]
```

Grades: 0 = irrelevant, 1 = useful background, 2 = direct answer. Unlisted sections are treated as grade 0; assess all sections for a small collection. Precision treats grades 1 and 2 as relevant and divides by k even when fewer than k results match. nDCG uses gains `2^grade - 1` and discounts by `log2(rank + 1)`. A query with no positive labels gets nDCG zero. Invalid or missing document IDs are rejected.

## What is in the repository?

| File | Purpose |
|---|---|
| `search.py` | File loading, tokenization, inverted index, ranking, snippets |
| `app.py` | Browser server and command-line interface |
| `web/` | HTML, CSS, and JavaScript interface; no build step |
| `data/source_notes.json` | Published Wikipedia lead text, with source links and licenses |
| `REFERENCES.md` | Article credits, revisions, contributor histories, and CC BY-SA terms |
| `data/sources.json` | Frozen source provenance and SHA-256 text hashes |
| `data/queries.json` | 18 queries and graded relevance judgments |
| `import_sources.py` | Explicit network refresh of the published source collection |
| `evaluate.py` | Precision@k and nDCG@k, JSON/CSV/report export |
| `tests/test_search.py` | Formula, ranking, import, metric, and HTTP checks |
| `docs/DESIGN.md` | How the implementation works and its limits |
| `docs/PROJECT_REPORT.md` | Scope, results, and failure analysis |
| `docs/TUTORIAL_SCRIPT.md` | Steps and speaking notes for a live tutorial |
| `docs/SUBMISSION_CHECKLIST.md` | Remaining publication and course steps |

## References

The implementation follows the standard ideas covered in CS 410: inverted indexes, vector-space retrieval, BM25, and ranked evaluation. Useful explanations: [Stanford IR book: TF-IDF](https://nlp.stanford.edu/IR-book/html/htmledition/tf-idf-weighting-1.html), [cosine scoring](https://nlp.stanford.edu/IR-book/html/htmledition/queries-as-vectors-1.html), and [ranked evaluation](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html). The code uses the formulas stated explicitly in `docs/DESIGN.md`; it does not claim bit-for-bit equivalence with Lucene.

## Assistance and scope

Development used Codex for the code, evaluation queries and labels, tests, documentation, and tutorial outline. The reading text comes from the published sources credited in REFERENCES.md. The evaluation uses reference articles and has no independent relevance assessor or user study. The recorded tutorial will be linked here when it is available.
