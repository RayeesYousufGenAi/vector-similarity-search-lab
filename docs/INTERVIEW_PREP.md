# Interview Preparation — `vector-similarity-search-lab`

- **Category:** RAG and Knowledge Systems
- **Target Role:** RAG & Embeddings Engineer
- **Problem Solved:** Computes cosine similarity across embedding vectors and returns ranked top-k document IDs without external dependencies.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
