# Query and judgment provenance

The corpus prose comes from published Wikipedia leads. The queries and relevance judgments are a separate, project-specific evaluation artifact, not text copied from those authors or labels supplied by the instructor.

Queries and labels were assigned after inspecting the source text and before running either ranker on the replacement corpus. Every unlisted document is treated as grade 0; listed grade 1 means useful background, and grade 2 means a direct answer. The selection is subjective and unreviewed by an independent assessor. Queries often contain article-title terms and can be easy for lexical rankers. Source authors do not endorse these judgments.

The source collection intentionally includes several neighboring concepts. For example, the vector-space-model lead is background for the cosine query, stemming is background for the query-expansion query, and the recommender-system lead is background for collaborative filtering. A different reader may judge these boundaries differently. The labels are kept in JSON so they can be inspected and revised explicitly.

These are 18 fixed small-collection queries, not evidence that the system generalizes to real student notes. No parameter tuning was performed against their results. Unknown-word behavior and mathematical correctness are checked separately in the automated suite.
