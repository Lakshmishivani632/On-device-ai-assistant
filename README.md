# Ask Your Document: an on-device AI assistant

Answers questions about the AICTE model curriculum (B.Tech AI and Data Science, 157 pages) and shows the pages it used. It runs on your laptop: no cloud model, no paid API. Internet is needed only for setup.

## Run it (Windows, Python 3.11)

1. Install Ollama from https://ollama.com/download
2. Download the model (about 1 GB): `ollama pull qwen2.5:1.5b`
3. In this folder: `python -m pip install -r requirements.txt`
4. Keep the PDF in this folder as `doc.pdf`
5. `python -m streamlit run app.py`, then open http://localhost:8501 (press Enter if asked for an email)

## How it works

`rag.py` splits each page into word chunks, picks the 3 best with BM25 keyword search, and asks the model to answer only from them.

## Test it

`python eval.py results.csv` runs the questions in `questions.txt`. Scoring is done by hand.

## Results (25 questions)

| Metric | Chunk 200 | Chunk 100 |
|---|---|---|
| Accuracy | 60% | 52% |
| Made-up rate | 28% | 12% |
| Average response time | 5.7 s | 2.9 s |

Model memory: 1.17 GB (measured on the first run). The app uses chunk 100 because it made up fewer answers.

## Demo video
https://drive.google.com/file/d/13VapmqjxK9KhDRF8HCUhdbvzqnq6YblN/view?usp=sharing

If the browser page does not load, run `python chat.py` in this folder.
