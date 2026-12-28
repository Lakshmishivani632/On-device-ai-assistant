import re
import time

import ollama
from pypdf import PdfReader
from rank_bm25 import BM25Okapi

MODEL = "qwen2.5:1.5b"
PDF = "doc.pdf"
CHUNK_WORDS = 100   # change to 100 for the before/after test
OVERLAP = 40
TOP_K = 3


def tokens(text):
    return re.findall(r"\w+", text.lower())


def load_index():
    chunks = []
    for page_no, page in enumerate(PdfReader(PDF).pages, start=1):
        words = (page.extract_text() or "").split()
        for i in range(0, len(words), CHUNK_WORDS - OVERLAP):
            chunks.append((page_no, " ".join(words[i:i + CHUNK_WORDS])))
    if not chunks:
        raise ValueError("No text found in doc.pdf. Use a PDF with selectable text, not a scan.")
    return chunks, BM25Okapi([tokens(text) for _, text in chunks])


def answer(question, chunks, bm25):
    start = time.time()
    scores = bm25.get_scores(tokens(question))
    best = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True)[:TOP_K]
    sources = [chunks[i] for i in best]
    context = "\n\n".join(f"[Page {p}] {t}" for p, t in sources)
    prompt = (
        "Answer using only the context below. Mention the page number. "
        "If the answer is not in the context, reply exactly: Not found in the document.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    )
    reply = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "num_ctx": 4096},
    )
    return reply["message"]["content"], sources, time.time() - start
