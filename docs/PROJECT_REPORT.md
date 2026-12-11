# Project report: Search My Class Notes

Khandakar Sayeem · ksayeem2 · CS 410 · December 10, 2026

## What the tool does

Remembering a topic is easier than remembering which file contains it. This project searches note-sized texts with BM25 and cosine TF-IDF. The two result columns let a user compare rankings, open the full text, inspect matched terms, and see how each score was built. It supports a folder of personal text/Markdown notes, but the bundled evaluation uses published reference readings about information retrieval and related course topics.

The implementation includes a text/Markdown folder loader, JSON loader, inverted index, both rankers, browser interface, terminal search, evaluation exports, and automated tests. It uses Python's standard library and plain browser JavaScript. Search does not require an API key or an external service.

## Source collection and credit

The corpus has 20 published English Wikipedia article leads, totaling 3,249 words. Topics include BM25, TF-IDF, cosine similarity, inverted indexes, tokenization, stemming, query expansion, evaluation, PageRank, language models, classification, clustering, and recommendations. The lead text was fetched through MediaWiki TextExtracts and was not replaced with generated prose. Plain-text extraction removes formatting and can flatten equations; users can follow each result's original-source link for the formatted version.

Text is credited to **Wikipedia contributors** under **CC BY-SA 4.0**. [REFERENCES.md](../REFERENCES.md) lists every article, its frozen revision, contributor history, and license. `data/sources.json` records retrieval details and SHA-256 hashes. These are reference readings, not instructor-provided or personal lecture notes. Wikipedia is collaboratively edited; this project does not make claims about every contributor's writing process or imply endorsement by the source authors.

## Evaluation setup

There are 18 fixed queries with relevance grades 0, 1, and 2. Grade 2 means a direct answer; grade 1 means useful background. Unlisted documents have grade 0. Codex assisted in writing the queries and assigning labels after reading the source text and before scoring the replacement collection. No independent assessor has checked the labels. Many queries contain article-title terms, so the test favors lexical matching and should not be treated as a general benchmark. `data/JUDGMENTS.md` explains the judgment process.

Both rankers use title plus body with the same case-folded tokenizer. BM25 uses k1=1.2 and b=0.75. Evaluation uses k=3. No parameters were tuned against these results.

## Measured results

| Method | Mean Precision@3 | Mean nDCG@3 |
|---|---:|---:|
| BM25 | 0.4444 | 0.9594 |
| Cosine TF-IDF | 0.4444 | 0.9574 |

These values come from `python evaluate.py` on the published-source snapshot. The earlier generated collection and its results were removed. Full query-level data is in `results/`. BM25's nDCG is about 0.002 higher here. The small difference and subjective labels do not justify a claim that BM25 is generally better.

Precision@3 always divides by three, even when only one relevant article exists or fewer than three articles match. That is why a query can have perfect nDCG while Precision@3 is only one third. nDCG measures the ordering of the available relevance grades; it does not prove all returned documents are useful.

## Examples and failures

- `PageRank link importance`: both methods put the PageRank article first. Only two documents match; the TF-IDF article is an irrelevant second hit under the supplied labels. nDCG is 1.0 because the only labeled relevant article is first.
- `query expansion synonyms spelling`: BM25 ranks query expansion first and stemming second. TF-IDF puts the query-likelihood article second and stemming third. BM25's nDCG is 1.0 and TF-IDF's is 0.9639 under these judgments.
- `inverse document frequency word importance`: both rank TF-IDF first but miss the BM25 background article in the top three. Both have nDCG 0.8262. A direct answer at the top does not imply all useful background was found.
- `precision recall relevant retrieved`: both rank precision and recall first, but the background DCG article is outside the top three. Both get nDCG 0.8262.
- `photosynthesis`: no matching term exists in the source collection, so both return an explicit no-match message. The system does not expand synonyms or provide semantic retrieval.

These examples also expose the limits of the labels. Calling an article useful background is subjective. The repository keeps both the labels and actual rankings so a reviewer can examine that judgment.

## Validation and limits

The suite has 12 tests covering hand-calculated scores and metrics, edge cases, parameter validation, file loading, HTTP input handling, query consistency, and provenance hashes for every source document. Chrome was used to inspect the search UI and result details. The exact check record is in `docs/VALIDATION.md`.

The corpus is small and its article introductions often contain their topic names. The evaluation has no independent judgments or user study and does not measure performance on actual class notes. Text extraction can flatten mathematical notation; the original-source links remain available. Phrase matching, semantic retrieval, PDF import, and persistent indexing are not implemented.

## Work and assistance

This is an individual project developed with Codex assistance for implementation, source import, queries, judgments, tests, documentation, and evaluation. The corpus prose belongs to the credited published sources. A recorded tutorial is still to be added.
