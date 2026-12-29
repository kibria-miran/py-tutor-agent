---
id: 09
title: Laying Out a RAG Project
objectives: [split a RAG app into ingest, chunk, retrieve and answer steps]
estimated_min: 20
---
## Concept
Retrieval-augmented generation (RAG) finds relevant text first, then asks
the model to answer from it. A clean layout keeps each step in its own
module: `ingest.py`, `chunk.py`, `retrieve.py`, `answer.py`.

Chunks usually overlap so a sentence cut at a boundary is not lost. Keep
the source name with every chunk so answers can be checked. Real systems
often use embeddings and a vector store; the word-overlap scorer below is
a stand-in that shows the structure without any extra library.

## Example (runnable)
```python
def chunk(text: str, size: int = 8, overlap: int = 2) -> list:
    if not 0 <= overlap < size:
        raise ValueError("need 0 <= overlap < size")
    words = text.split()
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, len(words), step)]


def retrieve(question: str, chunks: list, k: int = 2) -> list:
    wanted = set(question.lower().split())
    return sorted(
        chunks,
        key=lambda c: len(wanted & set(c["text"].lower().split())),
        reverse=True,
    )[:k]


docs = {
    "a.md": "A timeout stops a stalled request from hanging the program forever",
    "b.md": "A dataclass creates an init method for typed records",
}
chunks = [{"source": s, "text": t} for s, d in docs.items() for t in chunk(d)]
for hit in retrieve("why use a timeout", chunks):
    print(hit["source"], "->", hit["text"])
```

## Exercise
Add `build_prompt(question, hits)` that lists each chunk with its source and
tells the model to say it does not know when the sources lack the answer.

## Quiz
Q1: What does RAG do before answering? | A) retrieves relevant text B) retrains the model C) deletes the documents | answer: A
Q2: Why overlap chunks? | A) to use more disk B) to keep context across boundaries C) to hide the source | answer: B
Q3: Why store the source with each chunk? | A) to slow retrieval B) to avoid chunking C) so answers can be checked | answer: C
Q4: Which module should split documents? | A) chunk.py B) answer.py C) config.py | answer: A
Q5: What must overlap be compared with size? | A) larger than size B) smaller than size C) equal to size | answer: B
