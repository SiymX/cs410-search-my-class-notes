'use strict';
const form = document.querySelector('#search-form');
const input = document.querySelector('#query');
const status = document.querySelector('#status');
let requestNumber = 0;

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}
function highlighted(text, query) {
  const fragment = document.createDocumentFragment();
  const terms = new Set((query.toLocaleLowerCase().match(/[\p{L}\p{N}]+/gu) || []));
  // Build DOM nodes rather than inserting note text as HTML.
  let end = 0;
  for (const match of text.matchAll(/[\p{L}\p{N}]+/gu)) {
    fragment.append(document.createTextNode(text.slice(end, match.index)));
    fragment.append(terms.has(match[0].toLocaleLowerCase()) ? element('mark', '', match[0]) : document.createTextNode(match[0]));
    end = match.index + match[0].length;
  }
  fragment.append(document.createTextNode(text.slice(end)));
  return fragment;
}
function render(method, hits, query) {
  const container = document.getElementById(method);
  container.replaceChildren();
  if (!hits.length) { container.append(element('p', 'empty', 'No matching terms. Try a word that appears in the notes.')); return; }
  hits.forEach((hit, i) => {
    const card = element('article', 'card');
    card.append(element('div', 'rank', `${String(i + 1).padStart(2, '0')} / ${hit.id}`));
    const heading = element('h3'); heading.append(highlighted(hit.title, query)); card.append(heading);
    const snippet = element('p', 'snippet'); snippet.append(highlighted(hit.snippet, query)); card.append(snippet);
    card.append(element('div', 'score', `Score ${hit.score.toFixed(4)} · ${hit.source || 'Local notes'}`));
    if (hit.source_url && /^https?:\/\//.test(hit.source_url)) {
      const source = element('a', 'source-link', 'Read original source ↗');
      source.href = hit.source_url; source.target = '_blank'; source.rel = 'noopener noreferrer'; card.append(source);
    }
    const details = element('details'); details.append(element('summary', '', 'Read section & score breakdown'));
    const full = element('p', 'full'); full.append(highlighted(hit.text, query)); details.append(full);
    details.append(element('p', 'terms', Object.entries(hit.contributions).map(([t, s]) => `${t}: ${s.toFixed(4)}`).join(' · ')));
    card.append(details); container.append(card);
  });
}
async function search() {
  const q = input.value.trim();
  if (!q) { status.textContent = 'Type a word or phrase first.'; return; }
  const current = ++requestNumber;
  status.textContent = 'Searching…';
  try {
    const response = await fetch(`/api/search?${new URLSearchParams({q, k: document.querySelector('#k').value})}`);
    const data = await response.json();
    if (current !== requestNumber) return;
    if (!response.ok) throw new Error(data.error || 'Search failed.');
    render('bm25', data.bm25, q); render('tfidf', data.tfidf, q);
    status.textContent = `Results for “${q}” — ${data.bm25.length} BM25 / ${data.tfidf.length} TF-IDF matches shown.`;
  } catch (error) { if (current === requestNumber) status.textContent = `${error.message} Check that the local server is running.`; }
}
form.addEventListener('submit', event => { event.preventDefault(); search(); });
document.querySelectorAll('[data-query]').forEach(button => button.addEventListener('click', () => { input.value = button.dataset.query; search(); }));
fetch('/api/stats').then(r => { if (!r.ok) throw new Error(); return r.json(); }).then(data => {
  document.querySelector('#stats').textContent = `${data.documents} sections · ${data.vocabulary} terms · k₁=${data.k1}, b=${data.b}`;
  document.querySelector('#collection-note').textContent = data.sourced_collection
    ? 'Published reference text with source attribution and license on each result. The bundled corpus uses Wikipedia article leads about CS410 topics; these are not instructor-provided lecture notes.'
    : 'Searching the collection supplied with --corpus. Notes stay on this local server; no external service receives them.';
}).catch(() => { document.querySelector('#stats').textContent = 'Collection unavailable'; });
