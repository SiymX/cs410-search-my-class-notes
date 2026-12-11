# Video notes

Around 4–6 minutes should be enough. This is a suggested length, not a course rule. Record the running app and keep the text large enough to read.

## Start with the app

Show the search page.

“This is Search My Class Notes for CS410. The idea is to find a section when you remember the topic but not the file. It shows BM25 and TF-IDF results side by side. The included text comes from Wikipedia articles about course topics, and the sources are credited.”

## Show how it starts

Show `python app.py` in the project folder, then the local page. It needs Python 3.10 or later and no extra packages. If the app is already running, show that terminal instead of starting another copy.

“This loads the included readings and starts the app locally. Search works offline.”

## Try a search

Search `PageRank link importance`. Open the first result and point to the matched words, full text, and score breakdown. Show the original-source link and the references page.

“Both methods put PageRank first. I can read the section here or open the source page. The small breakdown shows which words added to the score. The scores use different scales, so the order is what matters when comparing the two sides.”

## Show where they differ

Choose three results and search `query expansion synonyms spelling`.

“Here BM25 puts stemming second. TF-IDF puts query likelihood second and stemming third. In the labels for this query, stemming counts as useful background, so BM25 does a little better.”

Search `photosynthesis`.

“This one has no matching words in the collection. So it comes back empty. The app matches words; it doesn't have a semantic search model.”

## Show the other input option

Point to the README's folder-loading example and JSON format.

“The same app can load text and Markdown files from a folder. Markdown headings split a file into sections. JSON also works. The Wikipedia readings are the included collection, not a claim that these are my own lecture notes.”

## Show the results and tests

Run `python evaluate.py` and `python -m unittest discover -s tests -v`. Open `results/REPORT.md`.

“There are 20 readings and 18 test queries. Both methods get about 0.444 Precision at three. BM25 gets about 0.959 nDCG and TF-IDF about 0.957. It's a small difference. Also, nobody else has checked the relevance labels, and some queries use the article names. So this doesn't prove one method is better in general.”

“Precision divides by three even when only one article is relevant. That's why it can be lower while nDCG is high. The tests check the formulas, file loading, search edge cases, and source hashes.”

## Finish

Show the README and references.

“The project has the code, instructions, source credits, and results for each query. A useful next step would be testing actual notes with labels checked by another person. Better phrase matching could help too.”

Watch the recording once before uploading. Check that the text is readable and no private tabs or keys are visible. Upload the finished video to Illinois Media Space and add the real link to GitHub and TextData.
