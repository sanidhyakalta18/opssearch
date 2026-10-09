# OpsSearch

An AI search assistant for logistics procedures, built with FastAPI,
Gemini and a browser-based interface.

## Features

- Searches local Markdown and text documents using Gemini embeddings.
- Retrieves the three most similar passages using cosine similarity.
- Generates answers with numbered source citations.
- Displays expandable source passages.
- Abstains when retrieved documents do not support an answer.
- Caches document embeddings and rebuilds the index when content changes.
- Includes six basic regression cases for answers, citations and abstention.

## Stack

Python 3.12, FastAPI, Google Gen AI SDK, NumPy, HTML, CSS and JavaScript.

## Run locally

Install uv, then run:

    uv sync

Create a local .env file:

    GOOGLE_API_KEY=your_key_here
    GEMINI_MODEL=gemini-3.5-flash-lite

Start the server:

    uv run uvicorn app:app --reload --host 127.0.0.1 --port 8001

Open http://127.0.0.1:8001.

## Example questions

- What should support do when a delivery address is incomplete?
- What should happen after 48 hours without tracking updates?
- How should repeated carrier API server errors be handled?

## Documents

Add .md or .txt files to the documents directory.
The next question automatically rebuilds the embedding cache when
document content changes.

Document passages and questions are sent to Google's Gemini API.
Use synthetic or appropriately authorized data.

## Evaluation

Run:

    uv run python evaluate.py

The initial local run passed 6/6 basic regression cases.
Results are saved locally to evaluation_report.json.

These checks cover expected keywords, source references and abstention.
They do not establish overall accuracy or prove factual faithfulness.
Model output can vary between runs.

## Limitations

- Local portfolio prototype using synthetic logistics SOPs.
- No live shipment data or carrier integrations.
- Cannot execute operational actions.
- Citation validation checks reference IDs, not semantic correctness.
- Uses a local vector index rather than a dedicated vector database.
- No authentication or rate limiting.
- Public deployment is pending.

## Development

Developed with AI assistance. The application code integrates document
chunking, embedding retrieval, cached indexing, structured generation
and a source inspection interface.

This is an independent portfolio project and is not affiliated with
ClickPost or any carrier.