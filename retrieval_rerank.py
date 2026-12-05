
"""
Experimental ranking methods for OpsSearch.

The original application is not modified.
"""

import re
import numpy as np


STOPWORDS = {
    "a", "an", "the", "is", "are", "to", "for",
    "of", "in", "on", "and", "or", "what", "how",
    "should", "do", "does", "when", "with",
    "be", "we", "our", "it", "can", "this",
}


def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return set(words) - STOPWORDS


def rank_passages(question, chunks, similarities,
                  method="baseline", top_k=3):

    cosine_scores = np.asarray(
        similarities, dtype=float
    )

    if method == "baseline":
        return np.argsort(cosine_scores)[::-1][:top_k]
    if method == "capability":
        query = question.lower()

        capability_terms = (
            "can the assistant",
            "can this tool",
            "can opssearch",
            "can the system",
            "does the assistant",
            "does this tool",
        )

        adjusted_scores = cosine_scores.copy()

        if any(term in query for term in capability_terms):
            for i, chunk in enumerate(chunks):
                if chunk["heading"] == "Demo scope":
                        adjusted_scores[i] += 0.20

        return np.argsort(adjusted_scores)[::-1][:top_k]
    if method != "hybrid":
        raise ValueError(f"Unknown ranking method: {method}")

    query_tokens = tokenize(question)
    lexical_scores = []

    for chunk in chunks:
        heading_tokens = tokenize(chunk["heading"])
        content_tokens = tokenize(chunk["text"])

        if not query_tokens:
            lexical_scores.append(0.0)
            continue

        heading_matches = len(
            query_tokens & heading_tokens
        )

        content_matches = len(
            query_tokens & content_tokens
        )

        lexical_score = (
            2 * heading_matches + content_matches
        ) / (3 * len(query_tokens))

        lexical_scores.append(lexical_score)

    lexical_scores = np.asarray(lexical_scores)

    hybrid_scores = (
        cosine_scores + 0.15 * lexical_scores
    )

    return np.argsort(hybrid_scores)[::-1][:top_k]
