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

## Retrieval Evaluation and Improvements

### Objective

Improve the reliability of document retrieval by evaluating
individual queries, identifying ranking failures, and testing
alternative retrieval strategies.

### Evaluation Setup

The system was evaluated using:

- 24 labelled development questions.
- 8 additional validation questions.
- 6 existing end-to-end regression tests.

The retrieval evaluation measures:

- Recall@3
- Mean Reciprocal Rank (MRR)
- Top-1 retrieval accuracy

### Retrieval Strategies Compared

1. Baseline: Gemini embeddings with cosine similarity.
2. Hybrid: Cosine similarity with lexical-overlap boosting.
3. Capability-aware: Cosine similarity with targeted reranking
   for questions about the assistant's capabilities.

### Development Set Results (24 Questions)

| Metric | Baseline | Hybrid | Capability-Aware |
|---|---|---|---|
| Recall@3 | 1.000 | 1.000 | 1.000 |
| MRR | 0.972 | 0.972 | 1.000 |
| Top-1 Accuracy | 95.8% | 95.8% | 100% |

### Additional Validation (8 Questions)

| Metric | Baseline | Capability-Aware |
|---|---|---|
| Recall@3 | 1.000 | 1.000 |
| MRR | 0.938 | 1.000 |
| Top-1 Accuracy | 87.5% | 100% |

### Failure Analysis

The baseline ranked the correct "Demo scope" document third for:

"Can the assistant update the delivery status of an order?"

The query contained operational terminology, but the user was
actually asking about the assistant's capabilities.

The lexical hybrid experiment did not improve retrieval rankings.

A capability-aware reranking rule moved the correct document
to first position.

On the additional validation set, the same strategy improved
the ranking of:

"Can the system contact customers on its own?"

The relevant document moved from second to first position.

### Regression Testing

After integrating capability-aware retrieval, all 6 existing
end-to-end regression tests passed with 0 API/runtime errors.

### Limitations

- All documents are synthetic logistics SOPs.
- The evaluation sets contain only 32 labelled questions.
- The capability-aware rule was developed using observed failures.
- Results do not establish generalization to production data.
- Retrieval relevance does not independently establish factual
  correctness of generated answers.

### Engineering Decision

Retained capability-aware reranking because it improved ranking
metrics on the evaluated questions without observed regressions.

The original cosine-similarity retriever remains available
for comparison in the evaluation scripts.
