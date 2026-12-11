"""Dependency-free lexical retrieval for short class-note sections."""
from __future__ import annotations

import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

TOKEN_RE = re.compile(r"[^\W_]+", re.UNICODE)


def tokenize(text: str) -> list[str]:
    """Case-fold Unicode letters/numbers. Hyphens split; no stemming/stop list."""
    return TOKEN_RE.findall(text.casefold())


@dataclass(frozen=True)
class Document:
    id: str
    title: str
    text: str
    source: str = ""
    source_url: str = ""
    license: str = ""


def validate_documents(records: list[dict]) -> list[Document]:
    if not isinstance(records, list):
        raise ValueError("Corpus must be a JSON array of documents.")
    documents, seen = [], set()
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Each document must be an object.")
        for key in ("id", "title", "text"):
            if not isinstance(record.get(key), str) or not record[key].strip():
                raise ValueError(f"Each document needs a nonempty string '{key}'.")
        if record["id"] in seen:
            raise ValueError(f"Duplicate document ID: {record['id']}")
        for key in ('source', 'source_url', 'license'):
            if not isinstance(record.get(key, ""), str):
                raise ValueError(f"Document {key} must be a string.")
        if record.get('source_url') and not record['source_url'].startswith(('https://', 'http://')):
            raise ValueError('Source URLs must start with http:// or https://.')
        seen.add(record["id"])
        documents.append(Document(**{k: record[k] for k in ("id", "title", "text")},
                                  source=record.get("source", ""), source_url=record.get('source_url', ''),
                                  license=record.get('license', '')))
    if not documents:
        raise ValueError("The corpus contains no documents.")
    return documents


def load_documents(path: str | Path) -> list[Document]:
    """JSON array or a directory recursively containing UTF-8 .txt/.md files.

    Markdown headings delimit sections; plain text files form one document.
    Relative path plus section number is a stable, unique ID within a corpus.
    """
    path = Path(path)
    if path.is_file():
        return validate_documents(json.loads(path.read_text(encoding="utf-8")))
    if not path.is_dir():
        raise ValueError(f"Corpus path does not exist: {path}")
    records = []
    for file in sorted(path.rglob("*")):
        if not file.is_file() or file.suffix.lower() not in {".txt", ".md"}:
            continue
        relative = file.relative_to(path).as_posix()
        text = file.read_text(encoding="utf-8-sig")
        title, body, sections = file.stem, [], []
        for line in text.splitlines():
            heading = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line) if file.suffix.lower() == ".md" else None
            if heading:
                if "\n".join(body).strip():
                    sections.append((title, "\n".join(body).strip()))
                title, body = heading.group(1), []
            else:
                body.append(line)
        if "\n".join(body).strip():
            sections.append((title, "\n".join(body).strip()))
        for number, (section_title, section_text) in enumerate(sections, 1):
            records.append(dict(id=f"{relative}::{number}", title=section_title,
                                text=section_text, source=relative))
    return validate_documents(records)


class SearchIndex:
    def __init__(self, documents: list[Document], k1: float = 1.2, b: float = 0.75):
        if not math.isfinite(k1) or k1 <= 0 or not math.isfinite(b) or not 0 <= b <= 1:
            raise ValueError("BM25 needs finite k1 > 0 and 0 <= b <= 1.")
        if not documents or len({d.id for d in documents}) != len(documents):
            raise ValueError("Provide a nonempty corpus with unique document IDs.")
        self.documents = {d.id: d for d in documents}
        self.k1, self.b = k1, b
        self.counts = {d.id: Counter(tokenize(d.title + " " + d.text)) for d in documents}
        self.lengths = {id_: sum(counts.values()) for id_, counts in self.counts.items()}
        self.average_length = sum(self.lengths.values()) / len(documents)
        self.postings = defaultdict(dict)
        for id_, counts in self.counts.items():
            for term, frequency in counts.items():
                self.postings[term][id_] = frequency
        n = len(documents)
        self.tfidf_idf = {t: math.log((1 + n) / (1 + len(p))) + 1 for t, p in self.postings.items()}
        self.bm25_idf = {t: math.log(1 + (n - len(p) + 0.5) / (len(p) + 0.5)) for t, p in self.postings.items()}
        self.norms = {id_: math.sqrt(sum((count * self.tfidf_idf[t]) ** 2 for t, count in counts.items()))
                      for id_, counts in self.counts.items()}

    def search(self, query: str, method: str = "bm25", k: int = 5) -> list[dict]:
        if method not in {"bm25", "tfidf"}:
            raise ValueError("Method must be bm25 or tfidf.")
        if not isinstance(k, int) or not 1 <= k <= 100:
            raise ValueError("k must be an integer from 1 to 100.")
        terms = Counter(t for t in tokenize(query) if t in self.postings)
        if not terms:
            return []
        contributions = defaultdict(dict)
        query_norm = math.sqrt(sum((qtf * self.tfidf_idf[t]) ** 2 for t, qtf in terms.items()))
        for term, qtf in terms.items():
            for id_, tf in self.postings[term].items():
                if method == "bm25":
                    length_ratio = self.lengths[id_] / self.average_length
                    score = self.bm25_idf[term] * tf * (self.k1 + 1) / (
                        tf + self.k1 * (1 - self.b + self.b * length_ratio))
                    # BM25 uses each distinct query term once.
                else:
                    score = qtf * tf * self.tfidf_idf[term] ** 2 / (query_norm * self.norms[id_])
                contributions[id_][term] = score
        ordered = sorted(contributions, key=lambda id_: (-sum(contributions[id_].values()), id_))[:k]
        result = []
        for id_ in ordered:
            doc = self.documents[id_]
            result.append(dict(id=id_, title=doc.title, source=doc.source, text=doc.text,
                               source_url=doc.source_url, license=doc.license,
                               snippet=make_snippet(doc.text, terms), score=sum(contributions[id_].values()),
                               contributions=contributions[id_]))
        return result

    def stats(self) -> dict:
        return dict(documents=len(self.documents), vocabulary=len(self.postings),
                    average_length=round(self.average_length, 2), k1=self.k1, b=self.b,
                    sourced_collection=all(d.source_url and d.license for d in self.documents.values()))


def make_snippet(text: str, terms, width: int = 230) -> str:
    match = next((m for m in TOKEN_RE.finditer(text) if m.group().casefold() in terms), None)
    start = max(0, match.start() - 65) if match else 0
    if start:
        space = text.find(" ", start)
        start = space + 1 if space >= 0 else start
    end = min(len(text), start + width)
    return ("…" if start else "") + text[start:end] + ("…" if end < len(text) else "")
