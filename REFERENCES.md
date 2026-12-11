# Corpus references and attribution

The search corpus contains published article lead text from English Wikipedia. It is not generated sample prose and is not represented as instructor-provided or personal lecture notes. Wikipedia is collaboratively edited; no claim is made about whether any contributor ever used AI.

Text is credited to **Wikipedia contributors** and reused under [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Article/history links provide author attribution. This license applies to the reused corpus text, including any adaptations; it does not imply endorsement of this project. Formatting is removed by MediaWiki TextExtracts; article lead prose is not rewritten. Search highlighting and snippets are presentation changes.

Retrieved December 10, 2026. Frozen revisions, exact text hashes, and extraction details are in `data/sources.json`. The bundled JSON permits offline evaluation. Running `import_sources.py` explicitly refreshes current revisions and may change the results.

| Document ID | Article / authors | Frozen revision | Contributor history | Words |
|---|---|---|---|---:|
| ir-overview | [Wikipedia contributors, Information retrieval](https://en.wikipedia.org/wiki/Information_retrieval) | [1387555692](https://en.wikipedia.org/w/index.php?oldid=1387555692) | [History](https://en.wikipedia.org/wiki/Information_retrieval?action=history) | 140 |
| ir-bm25 | [Wikipedia contributors, Okapi BM25](https://en.wikipedia.org/wiki/Okapi_BM25) | [1383710681](https://en.wikipedia.org/w/index.php?oldid=1383710681) | [History](https://en.wikipedia.org/wiki/Okapi_BM25?action=history) | 124 |
| ir-tfidf | [Wikipedia contributors, Tf–idf](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) | [1381781093](https://en.wikipedia.org/w/index.php?oldid=1381781093) | [History](https://en.wikipedia.org/wiki/Tf%E2%80%93idf?action=history) | 169 |
| ir-cosine | [Wikipedia contributors, Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity) | [1378075969](https://en.wikipedia.org/w/index.php?oldid=1378075969) | [History](https://en.wikipedia.org/wiki/Cosine_similarity?action=history) | 253 |
| ir-vector | [Wikipedia contributors, Vector space model](https://en.wikipedia.org/wiki/Vector_space_model) | [1381025225](https://en.wikipedia.org/w/index.php?oldid=1381025225) | [History](https://en.wikipedia.org/wiki/Vector_space_model?action=history) | 56 |
| index-inverted | [Wikipedia contributors, Inverted index](https://en.wikipedia.org/wiki/Inverted_index) | [1386673722](https://en.wikipedia.org/w/index.php?oldid=1386673722) | [History](https://en.wikipedia.org/wiki/Inverted_index?action=history) | 198 |
| index-token | [Wikipedia contributors, Lexical analysis](https://en.wikipedia.org/wiki/Lexical_analysis) | [1380827863](https://en.wikipedia.org/w/index.php?oldid=1380827863) | [History](https://en.wikipedia.org/wiki/Lexical_analysis?action=history) | 103 |
| index-stem | [Wikipedia contributors, Stemming](https://en.wikipedia.org/wiki/Stemming) | [1390055509](https://en.wikipedia.org/w/index.php?oldid=1390055509) | [History](https://en.wikipedia.org/wiki/Stemming?action=history) | 116 |
| index-stop | [Wikipedia contributors, Stop word](https://en.wikipedia.org/wiki/Stop_word) | [1387183267](https://en.wikipedia.org/w/index.php?oldid=1387183267) | [History](https://en.wikipedia.org/wiki/Stop_word?action=history) | 135 |
| ir-expansion | [Wikipedia contributors, Query expansion](https://en.wikipedia.org/wiki/Query_expansion) | [1388557203](https://en.wikipedia.org/w/index.php?oldid=1388557203) | [History](https://en.wikipedia.org/wiki/Query_expansion?action=history) | 151 |
| ir-feedback | [Wikipedia contributors, Relevance feedback](https://en.wikipedia.org/wiki/Relevance_feedback) | [1373488309](https://en.wikipedia.org/w/index.php?oldid=1373488309) | [History](https://en.wikipedia.org/wiki/Relevance_feedback?action=history) | 69 |
| eval-precision | [Wikipedia contributors, Precision and recall](https://en.wikipedia.org/wiki/Precision_and_recall) | [1388539455](https://en.wikipedia.org/w/index.php?oldid=1388539455) | [History](https://en.wikipedia.org/wiki/Precision_and_recall?action=history) | 365 |
| eval-ndcg | [Wikipedia contributors, Discounted cumulative gain](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) | [1383184584](https://en.wikipedia.org/w/index.php?oldid=1383184584) | [History](https://en.wikipedia.org/wiki/Discounted_cumulative_gain?action=history) | 105 |
| web-pagerank | [Wikipedia contributors, PageRank](https://en.wikipedia.org/wiki/PageRank) | [1390038514](https://en.wikipedia.org/w/index.php?oldid=1390038514) | [History](https://en.wikipedia.org/wiki/PageRank?action=history) | 130 |
| lm-query | [Wikipedia contributors, Query likelihood model](https://en.wikipedia.org/wiki/Query_likelihood_model) | [1315595789](https://en.wikipedia.org/w/index.php?oldid=1315595789) | [History](https://en.wikipedia.org/wiki/Query_likelihood_model?action=history) | 55 |
| lm-smoothing | [Wikipedia contributors, Additive smoothing](https://en.wikipedia.org/wiki/Additive_smoothing) | [1372547969](https://en.wikipedia.org/w/index.php?oldid=1372547969) | [History](https://en.wikipedia.org/wiki/Additive_smoothing?action=history) | 199 |
| text-classify | [Wikipedia contributors, Naive Bayes classifier](https://en.wikipedia.org/wiki/Naive_Bayes_classifier) | [1390244712](https://en.wikipedia.org/w/index.php?oldid=1390244712) | [History](https://en.wikipedia.org/wiki/Naive_Bayes_classifier?action=history) | 195 |
| text-cluster | [Wikipedia contributors, K-means clustering](https://en.wikipedia.org/wiki/K-means_clustering) | [1389946174](https://en.wikipedia.org/w/index.php?oldid=1389946174) | [History](https://en.wikipedia.org/wiki/K-means_clustering?action=history) | 229 |
| rec-content | [Wikipedia contributors, Recommender system](https://en.wikipedia.org/wiki/Recommender_system) | [1389263785](https://en.wikipedia.org/w/index.php?oldid=1389263785) | [History](https://en.wikipedia.org/wiki/Recommender_system?action=history) | 190 |
| rec-collab | [Wikipedia contributors, Collaborative filtering](https://en.wikipedia.org/wiki/Collaborative_filtering) | [1389253245](https://en.wikipedia.org/w/index.php?oldid=1389253245) | [History](https://en.wikipedia.org/wiki/Collaborative_filtering?action=history) | 267 |

## Reuse terms

When redistributing the corpus, preserve this attribution file, source links, license notice, and the indication that formatting was removed. If you modify the reused text, identify your changes and share the adapted text under CC BY-SA 4.0 or a compatible license. See the [license deed](https://creativecommons.org/licenses/by-sa/4.0/) and [legal code](https://creativecommons.org/licenses/by-sa/4.0/legalcode).

Wikipedia explains its reuse/attribution requirements at https://en.wikipedia.org/wiki/Wikipedia:Reusing_Wikipedia_content .
