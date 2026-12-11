# Tutorial recording guide

Suggested length: about 4–6 minutes; the checked instructions did not specify a required length. Record the real app and terminal. Upload the finished recording to Illinois Media Space, verify grader access, and add its real URL to GitHub and TextData.

Use these as speaking notes, in your own words. Keep the source and assistance statements accurate.

## 1. Introduce the tool — 30 seconds

Show http://127.0.0.1:8765.

“This is Search My Class Notes for CS 410. It searches a collection of short reference texts with BM25 and cosine TF-IDF. The bundled material is published Wikipedia text about course topics, with references and source links. It is not my personal or instructor-provided notes. I used Codex to help implement and test the project.”

## 2. Show startup — 30 seconds

In the project folder, show `python app.py`. Python 3.10 or later is required; no extra packages are needed. If a server already runs, show its terminal or stop it with Ctrl+C before restarting.

“This loads the frozen reference collection and starts a local server. Search works offline. An optional import script can refresh the published sources, but it is not needed to run the app.”

## 3. Search and inspect sources — 60 seconds

Search `PageRank link importance`. Expand the first BM25 result to show the full text and term contributions. Point out the Wikipedia contributor credit and CC BY-SA notice. Open “Read original source” to show the frozen article revision, then return to the app. Open the footer's references page to show all source citations.

“Both methods put PageRank first. The source link lets someone check the original text, and the references page credits all the articles. The prose was fetched from those sources rather than generated. The result breakdown shows the terms contributing to each score. Scores have different scales across methods, so I compare their order.”

## 4. Compare rankings and a failure — 60 seconds

Select three results. Search `query expansion synonyms spelling`.

“BM25 places stemming second, while TF-IDF places query likelihood second and stemming third. Under the supplied labels, stemming is useful background, so BM25 scores slightly better on this query.”

Search `photosynthesis`.

“There is no matching term here, so neither method returns a result. This is lexical search, with no semantic fallback.”

## 5. Load other notes — 30 seconds

Show the README's folder-loading instructions and the JSON schema.

`python app.py --corpus "path/to/my-notes" --port 8766`

“A UTF-8 text file becomes one document. Markdown headings create sections. A JSON file also works, with an ID, title, and text. The bundled references are just the default collection; the same code can search personal notes.”

## 6. Show evaluation and checks — 60 seconds

Run `python evaluate.py` and `python -m unittest discover -s tests -v`. Open `results/REPORT.md` and `REFERENCES.md`.

“The replacement collection has 20 published article leads and 18 queries. Both methods get about 0.444 Precision at three. BM25 gets about 0.959 nDCG, and TF-IDF gets about 0.957. Precision divides by three even when there is only one relevant article. The queries and labels were created with Codex assistance and have not been independently assessed. The small result difference does not establish a general winner.”

“The tests check formula calculations, metrics, imports, invalid inputs, and the provenance hashes of the source texts.”

## 7. Close — 20 seconds

Show the README and project report.

“The repository has run instructions, implementation details, source citations, and the full query results. The next useful step would be independent relevance judgments on actual lecture notes. Better phrase handling and vocabulary matching would also help.”

Watch the finished recording before publishing. Make sure text is readable and that private tabs and credentials are out of view. A script is not a recorded tutorial; add only the real recording link once it exists.
