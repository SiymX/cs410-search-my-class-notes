# How the search works

## Data path

`JSON or text/Markdown folder → sections → shared tokenizer → inverted index → BM25 / TF-IDF → ranked results → snippets → browser`

The app builds its index in memory when it starts. No database is needed. If the notes change, restart the app to pick them up.

## Preparing the text

Each section is searched as title plus body. The title is included once and gets no extra weight. The included collection has the opening text from 20 Wikipedia articles, with credits and CC BY-SA 4.0 licensing. `import_sources.py` retrieves published text through MediaWiki TextExtracts; it does not generate replacements. `REFERENCES.md` and `data/sources.json` show where each text came from. Unicode case folding handles capitalization. Letters and numbers are kept as tokens. Underscores and hyphens split words. No stemming, stop-word removal, phrase matching, or synonym expansion is applied. Both rankers use exactly the same tokens.

For each document, the index keeps its length and word counts. A postings dictionary records which documents contain each word and how often. Document frequency is the number of documents in that list. Search only scores documents with a matching query word. The index also precomputes document vector lengths for TF-IDF. Memory use grows with the total number of distinct document-term pairs. Building the index is linear in token count, followed by vector-norm computation. Search traverses query postings and sorts matching documents in O(M log M) for M candidates. This is enough for a small notes collection. It has not been tested on millions of sections.

## BM25

For a distinct query term t in document d:

```
idf(t) = ln(1 + (N - df(t) + 0.5) / (df(t) + 0.5))
contribution(t,d) = idf(t) * tf(t,d) * (k1 + 1)
                    / [tf(t,d) + k1 * (1 - b + b * length(d)/avg_length)]
score(q,d) = sum of contributions for distinct matching query terms
```

Defaults: k1 = 1.2 and b = 0.75. Repeated query words contribute only once to BM25. Repeating a word in a document adds less and less to the score. Setting b to zero removes the length penalty. This version uses positive IDF values. BM25 is still something to compare against labels, not an automatic winner.

## Cosine TF-IDF

```
idf(t) = ln((1 + N) / (1 + df(t))) + 1
document_weight(t,d) = raw_tf(t,d) * idf(t)
query_weight(t,q) = raw_tf(t,q) * idf(t)
score(q,d) = dot(query_vector, document_vector)
             / (query_norm * document_norm)
```

Only terms in the collection vocabulary enter the query vector. This choice means an unknown query term does not rescale all known-term matches. Repeating query terms affects the TF-IDF query direction. Empty and entirely unknown queries return no results. Documents with no matching terms are not returned. If two scores tie, document ID decides the order. That keeps repeated runs consistent.

## Interface and HTTP API

The standard-library HTTP server binds to 127.0.0.1. Routes are an explicit allowlist; arbitrary files cannot be requested. `GET /api/stats` describes the active collection. `GET /api/search?q=...&k=3` returns both ranked lists, full section text, snippets, scores, and per-term contributions. k must be 1–100 and queries are limited to 500 characters. The browser renders note text with DOM text nodes rather than inserting it as HTML. External resources are not required and a Content Security Policy restricts content to the local site. This is a local teaching tool and should not be exposed as a public server.

The browser highlights matching words, lets the user expand sections, offers example queries, and states that scores have different scales. A request counter prevents a slower response for an older query from replacing a newer search. At narrow widths the two result columns stack. A live status region announces results to assistive technology. JavaScript lowercasing for display is an approximation to Python case folding: some Unicode forms, such as German ß, may match in retrieval without being highlighted.

## Evaluation and checks

`evaluate.py` evaluates both rankers on the same corpus and labels. The CSV and JSON keep the results for each query, so it is possible to see the mistakes behind the average. `tests/test_search.py` checks BM25 and TF-IDF against independent hand calculations, verifies graded nDCG, deterministic ties, out-of-vocabulary behavior, b=0, invalid inputs, Markdown imports, and HTTP input handling. A source check verifies the text hashes, article versions, and licenses. Each browser result links to its source revision, and `/references` exposes the complete source list. It also validates every included query against the corpus.

## Limits and possible next steps

The query and text need to share words. `automobile` will not retrieve a section that only says `car`. Common words can bring in weak results because there is no stop-word list. For example, `model` can match several unrelated topics. There is no exact-phrase or Boolean-query syntax. Large unstructured text files should be split into smaller sections before loading; Markdown headings make that easier. No OCR, PDF parsing, authentication, persistent index, semantic model, relevance-feedback loop, or user study is included. These are possible next steps.
