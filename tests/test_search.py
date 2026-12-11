import json
import hashlib
import math
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

from app import create_handler
from evaluate import ndcg_at_k, precision_at_k, run_evaluation
from search import Document, SearchIndex, load_documents, tokenize, validate_documents


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.docs = [Document('a', 'One', 'apple apple banana'), Document('b', 'Two', 'apple carrot'),
                     Document('c', 'Three', 'pear melon')]
        self.index = SearchIndex(self.docs)

    def test_bm25_matches_hand_calculation(self):
        # Titles count as one token: lengths 4, 3, 3; df(apple)=2.
        expected = math.log(1 + 1.5 / 2.5) * 2 * 2.2 / (2 + 1.2 * (.25 + .75 * 4 / (10/3)))
        result = self.index.search('apple', 'bm25')
        self.assertEqual(result[0]['id'], 'a')
        self.assertAlmostEqual(result[0]['score'], expected)

    def test_tfidf_matches_hand_calculation(self):
        weights = self.index.tfidf_idf
        norm = math.sqrt(weights['one'] ** 2 + (2 * weights['apple']) ** 2 + weights['banana'] ** 2)
        result = {r['id']: r for r in self.index.search('apple', 'tfidf')}
        self.assertAlmostEqual(result['a']['score'], 2 * weights['apple'] / norm)

    def test_empty_unknown_and_punctuation(self):
        for query in ('', '!!!', 'zzzzzz'):
            for method in ('bm25', 'tfidf'):
                self.assertEqual(self.index.search(query, method), [])
        self.assertEqual(tokenize('TF-IDF CAFÉ Straße'), ['tf', 'idf', 'café', 'strasse'])

    def test_ties_are_stable_and_repeated_bm25_terms_are_ignored(self):
        index = SearchIndex([Document('z', 'Same', 'apple'), Document('a', 'Same', 'apple')])
        for method in ('bm25', 'tfidf'):
            self.assertEqual([r['id'] for r in index.search('apple', method)], ['a', 'z'])
        self.assertEqual(index.search('apple'), index.search('apple apple'))

    def test_oov_does_not_change_known_query_scores(self):
        for method in ('bm25', 'tfidf'):
            self.assertEqual(self.index.search('apple', method), self.index.search('apple zzzz', method))

    def test_b_zero_removes_length_penalty(self):
        docs = [Document('a', 'Notes', 'apple'), Document('b', 'Notes', 'apple ' + 'filler ' * 30)]
        no_length = SearchIndex(docs, b=0).search('apple')
        self.assertAlmostEqual(no_length[0]['score'], no_length[1]['score'])
        self.assertGreater(SearchIndex(docs).search('apple')[0]['score'], SearchIndex(docs).search('apple')[1]['score'])

    def test_metrics_hand_calculation(self):
        labels = {'a': 2, 'b': 1}
        self.assertEqual(precision_at_k(['a'], labels, 3), 1/3)
        expected = (1 + 3/math.log2(3)) / (3 + 1/math.log2(3))
        self.assertAlmostEqual(ndcg_at_k(['b', 'a'], labels, 3), expected)
        self.assertEqual(ndcg_at_k([], labels, 3), 0)
        self.assertEqual(ndcg_at_k(['a', 'b'], labels, 3), 1)
        self.assertEqual(ndcg_at_k(['a'], {}, 3), 0)

    def test_reject_bad_inputs(self):
        for params in ({'k1':0}, {'b':2}, {'k1':float('nan')}, {'b':float('inf')}):
            with self.assertRaises(ValueError): SearchIndex(self.docs, **params)
        for k in (0, -1, 101):
            with self.assertRaises(ValueError): self.index.search('apple', k=k)
        with self.assertRaises(ValueError): self.index.search('apple', 'wrong')
        with self.assertRaises(ValueError): validate_documents([dict(id='a', title='x', text='x')] * 2)
        with self.assertRaises(ValueError): validate_documents([dict(id='a', title='x', text='x', source_url='javascript:alert(1)')])
        with self.assertRaises(ValueError): run_evaluation(self.index, [dict(id='q', query='x', relevance={'missing':2})], 3)

    def test_imports_markdown_sections_and_utf8(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'lecture.md').write_text('# Café\nFirst section.\n## Second\nUnicode résumé.', encoding='utf-8')
            (root / 'plain.txt').write_text('A plain note.', encoding='utf-8')
            docs = load_documents(root)
            self.assertEqual([d.id for d in docs], ['lecture.md::1', 'lecture.md::2', 'plain.txt::1'])
            self.assertEqual(docs[0].title, 'Café')
            (root / 'empty.json').write_text('[]', encoding='utf-8')
            with self.assertRaises(ValueError): load_documents(root / 'empty.json')

    def test_sourced_evaluation_has_18_queries_and_bounded_metrics(self):
        root = Path(__file__).resolve().parents[1]
        result = run_evaluation(SearchIndex(load_documents(root / 'data/source_notes.json')),
                                json.loads((root / 'data/queries.json').read_text()), 3)
        self.assertEqual(result['queries'], 18)
        self.assertEqual(len(result['per_query']), 36)
        for row in result['per_query']:
            self.assertTrue(0 <= row['precision'] <= 1)
            self.assertTrue(0 <= row['ndcg'] <= 1.00000001)

    def test_published_corpus_provenance(self):
        root = Path(__file__).resolve().parents[1]
        records = json.loads((root / 'data/source_notes.json').read_text(encoding='utf-8'))
        sources = {s['id']: s for s in json.loads((root / 'data/sources.json').read_text(encoding='utf-8'))}
        self.assertEqual(len(records), 20)
        self.assertEqual({d['id'] for d in records}, set(sources))
        for record in records:
            source = sources[record['id']]
            self.assertEqual(hashlib.sha256(record['text'].encode('utf-8')).hexdigest(), source['sha256'])
            self.assertEqual(record['source_url'], source['revision_url'])
            self.assertEqual(record['license'], 'CC BY-SA 4.0')
            self.assertIn(str(source['revision']), record['source_url'])
            self.assertGreater(source['words'], 20)

    def test_http_search_validation_and_no_path_traversal(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), create_handler(self.index))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f'http://127.0.0.1:{server.server_port}'
        try:
            with urlopen(base + '/api/search?q=apple&k=3') as response:
                data = json.load(response)
                self.assertEqual(data['bm25'][0]['id'], 'a')
                self.assertIn('default-src', response.headers['Content-Security-Policy'])
            with urlopen(base + '/references') as response:
                references = response.read().decode('utf-8')
                self.assertIn('CC BY-SA 4.0', references)
                self.assertIn('Wikipedia contributors', references)
            for path, code in (('/api/search?q=a&k=no',400), ('/api/search?q=a&k=0',400), ('/../search.py',404)):
                with self.assertRaises(HTTPError) as caught: urlopen(base + path)
                self.assertEqual(caught.exception.code, code)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == '__main__':
    unittest.main()
