"""Reproducible ranked-retrieval evaluation; no network calls."""
import argparse
import csv
import json
import math
from pathlib import Path
from search import SearchIndex, load_documents

ROOT = Path(__file__).resolve().parent


def precision_at_k(ranked_ids, judgments, k):
    return sum(judgments.get(id_, 0) > 0 for id_ in ranked_ids[:k]) / k


def ndcg_at_k(ranked_ids, judgments, k):
    def dcg(grades):
        return sum((2 ** grade - 1) / math.log2(rank + 2) for rank, grade in enumerate(grades))
    ideal = dcg(sorted(judgments.values(), reverse=True)[:k])
    actual = dcg([judgments.get(id_, 0) for id_ in ranked_ids[:k]])
    return actual / ideal if ideal else 0.0


def run_evaluation(index, queries, k):
    if not queries:
        raise ValueError("At least one evaluation query is required.")
    rows, seen = [], set()
    for query in queries:
        if query['id'] in seen:
            raise ValueError("Duplicate query ID.")
        seen.add(query['id'])
        if not isinstance(query['query'], str) or not query['query'].strip():
            raise ValueError("Each evaluation query needs nonempty text.")
        judgments = query['relevance']
        if not judgments or any(id_ not in index.documents for id_ in judgments):
            raise ValueError("Each query needs judgments referring to existing document IDs.")
        if any(type(grade) is not int or grade not in {0, 1, 2} for grade in judgments.values()):
            raise ValueError("Grades must be integers 0, 1 or 2.")
        for method in ('bm25', 'tfidf'):
            hits = index.search(query['query'], method, k)
            ids = [hit['id'] for hit in hits]
            rows.append(dict(query_id=query['id'], query=query['query'], method=method,
                             precision=precision_at_k(ids, judgments, k),
                             ndcg=ndcg_at_k(ids, judgments, k), ranked_ids=ids))
    means = {}
    for method in ('bm25', 'tfidf'):
        subset = [r for r in rows if r['method'] == method]
        means[method] = {metric: sum(r[metric] for r in subset) / len(subset) for metric in ('precision', 'ndcg')}
    return dict(k=k, queries=len(queries), corpus=index.stats(), means=means, per_query=rows,
                caveat="Published Wikipedia article leads, credited to Wikipedia contributors under CC BY-SA 4.0; see REFERENCES.md and data/sources.json. Queries and relevance judgments are project-specific and have not been independently assessed. Unlisted documents have grade 0. This is a small reference-text evaluation, not an evaluation of personal lecture notes.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--corpus', default=str(ROOT / 'data/source_notes.json'))
    parser.add_argument('--queries', default=str(ROOT / 'data/queries.json'))
    parser.add_argument('--k', type=int, default=3)
    parser.add_argument('--output', default=str(ROOT / 'results'))
    args = parser.parse_args()
    result = run_evaluation(SearchIndex(load_documents(args.corpus)),
                            json.loads(Path(args.queries).read_text(encoding='utf-8')), args.k)
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    (output / 'evaluation.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    with (output / 'per_query.csv').open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=['query_id', 'query', 'method', 'precision', 'ndcg', 'ranked_ids'])
        writer.writeheader()
        for row in result['per_query']:
            writer.writerow({**row, 'ranked_ids': ' | '.join(row['ranked_ids'])})
    lines = ['# Sourced reference collection evaluation', '', result['caveat'], '',
             f"{result['corpus']['documents']} sections; {result['queries']} queries; k={args.k}.", '',
             '| Method | Precision@k | nDCG@k |', '|---|---:|---:|']
    for method, metrics in result['means'].items():
        lines.append(f"| {method} | {metrics['precision']:.4f} | {metrics['ndcg']:.4f} |")
    lines += ['', '## Per-query results', '', '| Query | BM25 top results | TF-IDF top results | BM25 nDCG | TF-IDF nDCG |', '|---|---|---|---:|---:|']
    for i in range(0, len(result['per_query']), 2):
        a, b = result['per_query'][i:i+2]
        lines.append(f"| {a['query']} | {', '.join(a['ranked_ids'])} | {', '.join(b['ranked_ids'])} | {a['ndcg']:.4f} | {b['ndcg']:.4f} |")
    lines += ['', '## Reading these numbers', '',
              'Precision counts grades 1 and 2 as relevant and always divides by k, even if fewer results match. nDCG uses gains 2^grade−1 and log2(rank+1) discounts. Ties use ascending document ID. Both methods use title plus body with the same tokenizer.', '',
              'The text is published source material, while the queries and labels were authored for this small collection. Judgments were assigned before the ranking run but have not been independently assessed. Article-title queries can favor lexical matching. These results cannot establish which ranker works better on actual student notes. Use the CSV to inspect disagreements and add independent judgments before drawing that conclusion.']
    (output / 'REPORT.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(json.dumps(result['means'], indent=2))


if __name__ == '__main__':
    main()
