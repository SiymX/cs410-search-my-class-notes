# Search My Class Notes — project report

Khandakar Sayeem · ksayeem2 · CS 410 · December 10, 2026

## The idea

Sometimes you remember a topic but can't remember which file it was in. This app helps with that. Type a few words and it shows matching sections, with BM25 on one side and TF-IDF on the other. You can open a result, read the whole section, and check why it got that score.

The app can load text and Markdown notes from a folder, or read a JSON file. It runs locally with Python and doesn't need extra packages. There's also a terminal search option.

## Where the text comes from

The included collection has the opening text from 20 Wikipedia articles, about 3,249 words altogether. The topics are related to CS410: BM25, TF-IDF, indexing, query expansion, PageRank, evaluation, and a few others. These are reference readings. They aren't personal notes or notes posted by the instructor.

Every result credits Wikipedia contributors and links to the saved article revision. The text is used under CC BY-SA 4.0. The full credits are in [REFERENCES.md](../REFERENCES.md), and `data/sources.json` records the versions and text hashes. The wording comes from those sources. Plain-text extraction can make equations look messy, so the original page is linked too.

## How it was checked

The comparison uses 18 queries. Each article gets a relevance grade: 2 for a direct answer, 1 for useful background, and 0 for irrelevant. Articles not listed for a query count as 0. The labels were made after reading the text and before running the comparison. Nobody else has checked those labels, so there is some judgment involved.

Both methods search the title and body using the same tokens. BM25 uses k1=1.2 and b=0.75. The test looks at the first three results. The settings weren't adjusted to chase a better score.

## Results

| Method | Precision@3 | nDCG@3 |
|---|---:|---:|
| BM25 | 0.4444 | 0.9594 |
| Cosine TF-IDF | 0.4444 | 0.9574 |

These numbers come from `python evaluate.py`. The full results for every query are in `results/`.

BM25 is a little ahead on nDCG, about 0.002. Still a small test though. That difference isn't enough to say it will work better on everyone's notes. Several queries also use words from the article titles, which makes them easier to match.

Precision@3 divides by three even if there is only one relevant article. So a search can put the right article first, get perfect nDCG, and still have Precision@3 of one third. The two numbers answer different questions.

## What worked, and what didn't

- For `PageRank link importance`, both methods put PageRank first. The second hit is the TF-IDF article because it also contains “importance.” That second hit isn't useful for this query under the labels.
- For `query expansion synonyms spelling`, BM25 puts stemming second. TF-IDF puts query likelihood second and stemming third. Stemming is labeled useful background, so BM25 does a bit better here: 1.0 nDCG against 0.9639.
- For `inverse document frequency word importance`, both find TF-IDF first but miss the BM25 background article in the top three. Both get 0.8262 nDCG. Finding the main answer doesn't mean all useful results were found.
- For `photosynthesis`, there are no matching words, so the app shows no results. It doesn't understand synonyms or guess what a query means.

The labels aren't a perfect answer key. Another reader might judge the background articles differently. Keeping the labels and rankings in the project makes that easier to check.

## Testing and limits

All 12 automated tests passed. They check the ranking formulas against hand calculations, evaluation scores, file loading, invalid inputs, empty searches, and source hashes. The interface was also checked in Chrome. Details are in `docs/VALIDATION.md`.

The main limit is the small collection. There are no independent relevance judgments or user-study results, and this run doesn't show how well the app works on actual lecture notes. It also doesn't support PDF import, phrase queries, or semantic search. Those would need more work.

The code, references, tests, and reports are included. The recorded tutorial is available on [Illinois Media Space](https://mediaspace.illinois.edu/media/t/1_t1drb9q9). A [YouTube copy](https://www.youtube.com/watch?v=vR_AzgNmZPg) is also available.
