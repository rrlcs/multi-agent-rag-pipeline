# Multi-Agent RAG Pipeline (FastAPI)

A lightweight retrieval-augmented QA service with:
- Pinecone vector search (`retrieval/`)
- generator -> critic -> optimizer flow (`agents/`, `core/orchestrator.py`)
- Redis response cache (`utils/cache.py`)
- simple per-user in-memory memory store (`memory/store.py`)
- basic offline evaluation script (`eval/evaluate.py`)

## Project Flow

1. `POST /query` receives a query.
2. Cache is checked first (normalized query key).
3. If cache miss: relevant docs are retrieved from Pinecone.
4. Pipeline runs:
   - `generator` drafts answer
   - cheap confidence gate in orchestrator may accept early (`fast-path`)
   - otherwise `critic` scores it and `optimizer` may refine
5. Result is logged, cached, and returned.

## Folder Guide

- `main.py` - FastAPI entrypoint (`/query`)
- `core/` - LLM client + orchestration + baseline
- `agents/` - generator/critic/optimizer agent wrappers
- `prompts/` - prompt templates
- `retrieval/` - embed, upsert, and vector search logic
- `utils/` - Redis cache client + JSONL logger
- `memory/` - in-process user memory dict
- `eval/` - small dataset and evaluation script

## Prerequisites

- Python 3.10+
- Redis running locally on `localhost:6379`
- Pinecone account + index access
- OpenAI API key

## Environment Variables

Create `.env` in repo root:

```env
OPENAI_API_KEY=...
PINECONE_API_KEY=...
PINECONE_INDEX_NAME=...
```

## Setup

```bash
pip install -r requirements.txt
```

## Run API

```bash
uvicorn main:app --reload
```

Example request:

```bash
curl -i -X POST "http://127.0.0.1:8000/query?query=when%20to%20go%20vrindavana"
```

Cache visibility:
- `X-Cache: MISS` or `X-Cache: HIT` response header
- `cache_hit: false/true` in response JSON

## Upsert Data

Use `retrieval/upsert.py` to insert documents into Pinecone (via `upsert_texts(...)`).

## Evaluate

```bash
python eval/evaluate.py
```

Outputs per-query baseline vs multi-agent scores and timing, plus an aggregate summary.

