"""Fetch published Wikipedia lead text with provenance; never generate prose.

Run explicitly to refresh the collection. Search/evaluation work offline using
the committed snapshot. Refreshes may change source revisions and rankings.
"""
import hashlib
import html
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
PAGES = [
    ('ir-overview', 'Information retrieval'),
    ('ir-bm25', 'Okapi BM25'),
    ('ir-tfidf', 'Tf–idf'),
    ('ir-cosine', 'Cosine similarity'),
    ('ir-vector', 'Vector space model'),
    ('index-inverted', 'Inverted index'),
    ('index-token', 'Lexical analysis'),
    ('index-stem', 'Stemming'),
    ('index-stop', 'Stop word'),
    ('ir-expansion', 'Query expansion'),
    ('ir-feedback', 'Relevance feedback'),
    ('eval-precision', 'Precision and recall'),
    ('eval-ndcg', 'Discounted cumulative gain'),
    ('web-pagerank', 'PageRank'),
    ('lm-query', 'Query likelihood model'),
    ('lm-smoothing', 'Additive smoothing'),
    ('text-classify', 'Naive Bayes classifier'),
    ('text-cluster', 'K-means clustering'),
    ('rec-content', 'Recommender system'),
    ('rec-collab', 'Collaborative filtering'),
]


def main():
    records, sources = [], []
    # One small batch, not a crawl. MediaWiki returns plain published lead text.
    params = dict(action='query', prop='extracts|info', exintro=1, explaintext=1,
                  inprop='url', redirects=1, titles='|'.join(title for _, title in PAGES), format='json')
    request = Request('https://en.wikipedia.org/w/api.php?' + urlencode(params),
                      headers={'User-Agent': 'CS410-NotesSearch/1.0 (educational source attribution)'})
    with urlopen(request, timeout=60) as response:
        payload = json.load(response)
    normalized = {row['from']: row['to'] for row in payload['query'].get('normalized', [])}
    redirects = {row['from']: row['to'] for row in payload['query'].get('redirects', [])}
    pages = {page['title']: page for page in payload['query']['pages'].values()}
    for id_, requested in PAGES:
        title = redirects.get(normalized.get(requested, requested), normalized.get(requested, requested))
        page = pages[title]
        text = page.get('extract', '').strip()
        if 'missing' in page or len(text) < 100:
            raise ValueError(f'Missing or unexpectedly short published text: {requested}')
        revision = page['lastrevid']
        url = f'https://en.wikipedia.org/w/index.php?oldid={revision}'
        record = dict(id=id_, title=page['title'], text=text,
                      source=f"Wikipedia contributors — {page['title']} (CC BY-SA 4.0)",
                      source_url=url, license='CC BY-SA 4.0')
        records.append(record)
        sources.append(dict(id=id_, title=page['title'], author='Wikipedia contributors',
                            url=page['canonicalurl'], revision=revision, revision_url=url,
                            history_url=page['canonicalurl']+'?action=history',
                            license='CC BY-SA 4.0', license_url='https://creativecommons.org/licenses/by-sa/4.0/',
                            retrieved='2026-12-10', selection='Complete article lead returned as plain text by MediaWiki TextExtracts; formatting removed, prose not rewritten.',
                            sha256=hashlib.sha256(text.encode('utf-8')).hexdigest(), words=len(text.split())))
    data = ROOT / 'data'
    data.mkdir(exist_ok=True)
    (data / 'source_notes.json').write_text(json.dumps(records, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    (data / 'sources.json').write_text(json.dumps(sources, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    lines = ['# Corpus references and attribution', '',
             'The search corpus contains published article lead text from English Wikipedia. It is not generated sample prose and is not represented as instructor-provided or personal lecture notes. Wikipedia is collaboratively edited; no claim is made about whether any contributor ever used AI.', '',
             'Text is credited to **Wikipedia contributors** and reused under [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Article/history links provide author attribution. This license applies to the reused corpus text, including any adaptations; it does not imply endorsement of this project. Formatting is removed by MediaWiki TextExtracts; article lead prose is not rewritten. Search highlighting and snippets are presentation changes.', '',
             'Retrieved December 10, 2026. Frozen revisions, exact text hashes, and extraction details are in `data/sources.json`. The bundled JSON permits offline evaluation. Running `import_sources.py` explicitly refreshes current revisions and may change the results.', '',
             '| Document ID | Article / authors | Frozen revision | Contributor history | Words |', '|---|---|---|---|---:|']
    for source in sources:
        lines.append(f"| {source['id']} | [Wikipedia contributors, {source['title']}]({source['url']}) | [{source['revision']}]({source['revision_url']}) | [History]({source['history_url']}) | {source['words']} |")
    lines += ['', '## Reuse terms', '',
              'When redistributing the corpus, preserve this attribution file, source links, license notice, and the indication that formatting was removed. If you modify the reused text, identify your changes and share the adapted text under CC BY-SA 4.0 or a compatible license. See the [license deed](https://creativecommons.org/licenses/by-sa/4.0/) and [legal code](https://creativecommons.org/licenses/by-sa/4.0/legalcode).', '',
              'Wikipedia explains its reuse/attribution requirements at https://en.wikipedia.org/wiki/Wikipedia:Reusing_Wikipedia_content .']
    (ROOT / 'REFERENCES.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
    rows = ''.join('<tr><td>'+html.escape(s['id'])+'</td><td><a href="'+html.escape(s['url'], quote=True)+'">'+html.escape(s['title'])+'</a><br>Wikipedia contributors</td><td><a href="'+html.escape(s['revision_url'], quote=True)+'">'+str(s['revision'])+'</a></td><td><a href="'+html.escape(s['history_url'], quote=True)+'">Contributors</a></td></tr>' for s in sources)
    (ROOT / 'web/references.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Corpus references</title><link rel="stylesheet" href="/style.css"></head><body><main><a href="/">← Search notes</a><h1>References & attribution</h1><p>Published English Wikipedia article leads about information retrieval and related CS410 topics. Credited to Wikipedia contributors. Retrieved December 10, 2026.</p><p>Text reused under <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>. Formatting was removed by MediaWiki TextExtracts; prose was not rewritten. Snippets and highlights are presentation changes. These are reference readings, not instructor-provided lecture notes. Preserve attribution and the license when reusing the corpus; identify any changes and share adaptations under the same license.</p><table><thead><tr><th>Document</th><th>Article / authors</th><th>Frozen revision</th><th>History</th></tr></thead><tbody>'+rows+'</tbody></table><p>The repository REFERENCES.md and data/sources.json contain the complete provenance record and hashes.</p></main></body></html>\n', encoding='utf-8')
    print(f'Imported {len(records)} published article leads, {sum(s["words"] for s in sources)} words.')
    for record in records:
        print(record['id'], record['title'], ':', record['text'][:180].replace('\n',' '))


if __name__ == '__main__':
    main()
