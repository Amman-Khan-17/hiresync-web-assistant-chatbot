# HireSync RAG API

Run the RAG API locally:

1. Create venv:
   - `python -m venv venv`
   - Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (mac/linux)

2. Install deps:
   - `pip install -r requirements.txt`

3. Ingest KB (build vector DB):
   - `python main.py --reindex`  (or call /reindex endpoint)

4. Run API:
   - `python main.py`
   - Server: http://127.0.0.1:5000

Endpoints:
- POST /ask  { "query": "How to create a job?" }
- POST /reindex  (rebuilds the vector DB from data/hiresync_kb.md)
