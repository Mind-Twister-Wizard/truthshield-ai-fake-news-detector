"""
web_verifier.py
---------------
RapidAPI Real-Time News Data verification layer.

This module is server-side only. The RapidAPI key is read from an environment
variable named RAPIDAPI_KEY. Normal users of the web app never need to enter
or see the API key.
"""

import os
import re
from difflib import SequenceMatcher
from urllib.parse import urlparse

import requests

RAPIDAPI_HOST = os.getenv("RAPIDAPI_HOST", "real-time-news-data.p.rapidapi.com").strip()
RAPIDAPI_BASE_URL = f"https://{RAPIDAPI_HOST}"

DEFAULT_COUNTRY = os.getenv("NEWS_COUNTRY", "US").strip()
DEFAULT_LANG = os.getenv("NEWS_LANG", "en").strip()

SEARCH_ENDPOINT = os.getenv("RAPIDAPI_SEARCH_ENDPOINT", "/search").strip()
FULL_STORY_ENDPOINT = "/full-story-coverage"


def get_rapidapi_key() -> str:
    """Read the API key at request time so local .env / Render env changes work."""
    return os.getenv("RAPIDAPI_KEY", "").strip()


def _build_query(title: str, text: str, max_words: int = 14) -> str:
    source = title.strip() if title and title.strip() else text.strip()
    words = re.findall(r"[A-Za-z0-9']+", source)
    return " ".join(words[:max_words])


def _headers():
    return {
        "x-rapidapi-key": get_rapidapi_key(),
        "x-rapidapi-host": RAPIDAPI_HOST,
        "Content-Type": "application/json",
    }


def _request_rapidapi(path: str, params: dict):
    if not get_rapidapi_key():
        return None

    try:
        response = requests.get(
            RAPIDAPI_BASE_URL + path,
            headers=_headers(),
            params=params,
            timeout=12,
        )
        response.raise_for_status()
        return response.json()
    except Exception as error:
        print("RapidAPI Real-Time News Data error:", error)
        return None


def _extract_items(data):
    """Extract article/story list from common RapidAPI response shapes."""
    if not data:
        return []

    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in ["data", "articles", "news", "results", "items"]:
            value = data.get(key)

            if isinstance(value, list):
                return value

            if isinstance(value, dict):
                for nested_key in ["articles", "news", "results", "items"]:
                    nested_value = value.get(nested_key)
                    if isinstance(nested_value, list):
                        return nested_value

    return []


def _normalize_article(item):
    title = item.get("title") or item.get("name") or item.get("headline") or ""
    url = item.get("link") or item.get("url") or item.get("article_url") or ""
    description = item.get("snippet") or item.get("description") or item.get("summary") or ""

    source = (
        item.get("source_name")
        or item.get("publisher")
        or item.get("source")
        or item.get("source_url")
        or "Unknown"
    )

    if isinstance(source, dict):
        source = source.get("name") or source.get("title") or "Unknown"

    if source == "Unknown" and url:
        parsed = urlparse(url)
        source = parsed.netloc.replace("www.", "") if parsed.netloc else "Unknown"

    story_id = item.get("story_id") or item.get("story") or item.get("storyId") or ""

    return {
        "title": title,
        "source": source,
        "url": url,
        "description": description,
        "story_id": story_id,
    }


def _search_news(query: str, page_size: int = 10):
    if not get_rapidapi_key():
        return []

    params = {
        "query": query,
        "country": DEFAULT_COUNTRY,
        "lang": DEFAULT_LANG,
        "limit": page_size,
    }

    data = _request_rapidapi(SEARCH_ENDPOINT, params)
    items = _extract_items(data)

    normalized = []
    for item in items:
        if isinstance(item, dict):
            normalized.append(_normalize_article(item))

            sub_articles = item.get("sub_articles") or item.get("articles") or []
            if isinstance(sub_articles, list):
                for sub in sub_articles:
                    if isinstance(sub, dict):
                        normalized.append(_normalize_article(sub))

    return normalized[:page_size]


def _similarity(a: str, b: str) -> float:
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def corroboration_score(title: str, text: str) -> dict:
    """
    Returns:
        {
          "score": float in [0,1] or None,
          "matched_sources": list of {source, title, url},
          "num_sources_checked": int,
          "available": bool
        }
    """
    query = _build_query(title, text)

    if not query:
        return {
            "score": 0.0,
            "matched_sources": [],
            "num_sources_checked": 0,
            "available": False,
        }

    if not get_rapidapi_key():
        return {
            "score": None,
            "matched_sources": [],
            "num_sources_checked": 0,
            "available": False,
        }

    articles = _search_news(query, page_size=10)

    if not articles:
        return {
            "score": 0.0,
            "matched_sources": [],
            "num_sources_checked": 0,
            "available": True,
        }

    matched = []
    distinct_sources = set()

    for article in articles:
        article_title = article.get("title", "")
        article_desc = article.get("description", "")
        source = article.get("source", "Unknown")
        url = article.get("url", "")

        title_similarity = _similarity(query, article_title)
        desc_similarity = _similarity(query, article_desc) if article_desc else 0.0
        best_similarity = max(title_similarity, desc_similarity)

        if best_similarity > 0.30:
            matched.append({"source": source, "title": article_title, "url": url})
            if source:
                distinct_sources.add(source)

    score = min(len(distinct_sources) / 4.0, 1.0)

    return {
        "score": score,
        "matched_sources": matched[:5],
        "num_sources_checked": len(articles),
        "available": True,
    }


def combine_with_model_score(model_prob_real: float, web_result: dict, web_weight: float = 0.35) -> dict:
    """
    Combines ML probability with RapidAPI real-time corroboration.
    """
    model_prob_real = float(model_prob_real)

    if not web_result.get("available") or web_result.get("score") is None:
        final_score = model_prob_real
        explanation = "Live news verification is not configured. Verdict is based on AI model analysis only."
    else:
        final_score = (1 - web_weight) * model_prob_real + web_weight * float(web_result["score"])
        n_sources = len(web_result.get("matched_sources", []))
        explanation = (
            f"Combined AI model analysis with real-time news coverage from {n_sources} matching source(s)."
            if n_sources > 0 else
            "No strong matching real-time coverage was found. This lowers confidence in a REAL verdict."
        )

    verdict = "REAL" if final_score >= 0.5 else "FAKE"

    return {
        "verdict": verdict,
        "confidence": round(float(final_score if verdict == "REAL" else 1 - final_score) * 100, 1),
        "model_score": round(model_prob_real * 100, 1),
        "web_score": (round(float(web_result["score"]) * 100, 1) if web_result.get("score") is not None else None),
        "explanation": explanation,
        "matched_sources": web_result.get("matched_sources", []),
        "sources_checked": web_result.get("num_sources_checked", 0),
        "web_available": web_result.get("available", False),
    }
