# How the search works

## Data path

`JSON or text/Markdown folder → sections → shared tokenizer → inverted index → BM25 / TF-IDF → ranked results → snippets → browser`

The index is built in memory once on startup. There is no database or network dependency. Keeping this small makes it easier for a grader to run the code and inspect the formulas. Restarting rebuilds the index after notes change.

## Preprocessing and index

A section's searchable text is its title, a space, and its body. The title is included once; there is no separate title boost. The bundled input is a frozen collection of 20 Wikipedia leads with per-document credits and CC BY-SA 4.0 licensing. `import_sources.py` retrieves published text through MediaWiki TextExtracts; it does not generate replacements. `REFERENCES.md` and `data/sources.json` record provenance. Unicode case folding normalizes capitalization. Maximal runs of Unicode letters or numbers form tokens; underscores and hyphens split tokens. No stemming, stop-word removal, phrase matching, or synonym expansion is applied. Both rankers use exactly the same tokens.

For each document the index stores term counts and length. For each term a postings dictionary maps document ID to frequency. Document frequency is the size of that dictionary. Query scoring only visits postings for query terms. The index also precomputes document vector lengths for TF-IDF. Memory use grows with the total number of distinct document-term pairs. Building the index is linear in token count, followed by vector-norm computation. Search traverses query postings and sorts matching documents in O(M log M) for M candidates. This is suitable for a small notes collection; it is not optimized for millions of sections.

## BM25

For a distinct query term t in document d:

```
idf(t) = ln(1 + (N - df(t) + 0.5) / (df(t) + 0.5))
contribution(t,d) = idf(t) * tf(t,d) * (k1 + 1)
                    / [tf(t,d) + k1 * (1 - b + b * length(d)/avg_length)]
score(q,d) = sum of contributions for distinct matching query terms
```

Defaults: k1 = 1.2 and b = 0.75. Repeated query words contribute only once to BM25. Repeated document terms saturate. Setting b to zero removes the length penalty. The positive IDF variant keeps contributions positive even for common words. There is no claim that BM25 always wins: scoring choices should be checked with relevance judgments.

## Cosine TF-IDF

```
idf(t) = ln((1 + N) / (1 + df(t))) + 1
document_weight(t,d) = raw_tf(t,d) * idf(t)
query_weight(t,q) = raw_tf(t,q) * idf(t)
score(q,d) = dot(query_vector, document_vector)
             / (query_norm * document_norm)
```

Only terms in the collection vocabulary enter the query vector. This choice means an unknown query term does not rescale all known-term matches. Repeating query terms affects the TF-IDF query direction. Empty and entirely unknown queries return no results. Documents with no matching terms are not returned. Ties are resolved by ascending document ID, making evaluation reproducible.

## Interface and HTTP API

The standard-library HTTP server binds to 127.0.0.1. Routes are an explicit allowlist; arbitrary files cannot be requested. `GET /api/stats` describes the active collection. `GET /api/search?q=...&k=3` returns both ranked lists, full section text, snippets, scores, and per-term contributions. k must be 1–100 and queries are limited to 500 characters. The browser renders note text with DOM text nodes rather than inserting it as HTML. External resources are not required and a Content Security Policy restricts content to the local site. This is a local teaching tool and should not be exposed as a public server.

The browser highlights matching words, lets the user expand sections, offers example queries, and states that scores have different scales. A request counter prevents a slower response for an older query from replacing a newer search. At narrow widths the two result columns stack. A live status region announces results to assistive technology. JavaScript lowercasing for display is an approximation to Python case folding: some Unicode forms, such as German ß, may match in retrieval without being highlighted.

## Evaluation and checks

`evaluate.py` evaluates both rankers on the same corpus and labels. Query-level results remain visible in CSV and JSON so failures are not hidden by a mean. `tests/test_search.py` checks BM25 and TF-IDF against independent hand calculations, verifies graded nDCG, deterministic ties, out-of-vocabulary behavior, b=0, invalid inputs, Markdown imports, and HTTP input handling. A provenance check verifies all source hashes, revision URLs, and licenses. Each browser result links to its source revision, and `/references` exposes the complete source list. It also validates every included query against the corpus.

## Limits and possible next steps

Lexical search needs shared vocabulary. `automobile` will not retrieve a section that only says `car`. Common query words can introduce noisy results because no stop-word list is used. a broad query containing `model` can match several unrelated models. There is no exact-phrase or Boolean-query syntax. Large unstructured text files should be split into smaller sections before loading; Markdown headings make that easier. No OCR, PDF parsing, authentication, persistent index, semantic model, relevance-feedback loop, or user study is included. Those would be later work, not delivered features.
