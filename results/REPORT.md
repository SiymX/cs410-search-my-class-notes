# Sourced reference collection evaluation

Published Wikipedia article leads, credited to Wikipedia contributors under CC BY-SA 4.0; see REFERENCES.md and data/sources.json. Queries and relevance judgments were authored with Codex assistance, not independent assessors. Unlisted documents have grade 0. This is a small reference-text evaluation, not an evaluation of personal lecture notes.

20 sections; 18 queries; k=3.

| Method | Precision@k | nDCG@k |
|---|---:|---:|
| bm25 | 0.4444 | 0.9594 |
| tfidf | 0.4444 | 0.9574 |

## Per-query results

| Query | BM25 top results | TF-IDF top results | BM25 nDCG | TF-IDF nDCG |
|---|---|---|---:|---:|
| finding resources for an information need | ir-overview, ir-expansion, ir-cosine | ir-overview, ir-expansion, ir-vector | 1.0000 | 1.0000 |
| probabilistic BM25 ranking | ir-bm25, ir-tfidf, eval-ndcg | ir-bm25, ir-tfidf, eval-ndcg | 1.0000 | 1.0000 |
| inverse document frequency word importance | ir-tfidf, index-inverted, ir-cosine | ir-tfidf, lm-query, index-stem | 0.8262 | 0.8262 |
| angle between vectors cosine similarity | ir-cosine, ir-vector, ir-feedback | ir-cosine, ir-vector, ir-feedback | 1.0000 | 1.0000 |
| inverted index word locations | index-inverted, index-stem, ir-tfidf | index-inverted, index-stem, ir-tfidf | 0.8262 | 0.8262 |
| lexical tokenization meaningful tokens | index-token | index-token | 1.0000 | 1.0000 |
| stemming inflected words root | index-stem, ir-expansion, index-stop | index-stem, ir-expansion, index-stop | 1.0000 | 1.0000 |
| stop words filtered natural language | index-stop, ir-expansion, index-token | index-stop, index-token, ir-expansion | 1.0000 | 1.0000 |
| query expansion synonyms spelling | ir-expansion, index-stem, lm-query | ir-expansion, lm-query, index-stem | 1.0000 | 0.9639 |
| relevance feedback explicit implicit | ir-feedback, ir-vector, eval-ndcg | ir-feedback, ir-vector, ir-bm25 | 1.0000 | 1.0000 |
| precision recall relevant retrieved | eval-precision, lm-query, ir-feedback | eval-precision, lm-query, ir-feedback | 0.8262 | 0.8262 |
| graded relevance discounted position ranking | eval-ndcg, ir-bm25, ir-tfidf | eval-ndcg, ir-tfidf, ir-bm25 | 0.8262 | 0.8262 |
| PageRank link importance | web-pagerank, ir-tfidf | web-pagerank, ir-tfidf | 1.0000 | 1.0000 |
| query likelihood language model | lm-query, ir-expansion, ir-tfidf | lm-query, ir-expansion, ir-vector | 1.0000 | 1.0000 |
| Laplace smoothing zero counts | lm-smoothing, ir-cosine | lm-smoothing, ir-cosine | 1.0000 | 1.0000 |
| Naive Bayes conditional independence classifier | text-classify, text-cluster | text-classify, text-cluster | 1.0000 | 1.0000 |
| k-means nearest centroid clusters | text-cluster, eval-precision, ir-cosine | text-cluster, eval-precision, ir-cosine | 0.9639 | 0.9639 |
| collaborative filtering user preferences predictions | rec-collab, rec-content, ir-vector | rec-collab, rec-content, ir-vector | 1.0000 | 1.0000 |

## Reading these numbers

Precision counts grades 1 and 2 as relevant and always divides by k, even if fewer results match. nDCG uses gains 2^grade−1 and log2(rank+1) discounts. Ties use ascending document ID. Both methods use title plus body with the same tokenizer.

The text is published source material, while the queries and labels were authored for this small collection. Judgments were assigned before the ranking run but have not been independently assessed. Article-title queries can favor lexical matching. These results cannot establish which ranker works better on actual student notes. Use the CSV to inspect disagreements and add independent judgments before drawing that conclusion.
