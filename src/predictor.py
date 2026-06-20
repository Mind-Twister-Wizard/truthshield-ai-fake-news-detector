"""
Lightweight Render-free predictor.
This version does NOT import torch, transformers, or sentence-transformers,
so it can run within Render free memory limits.
"""
from pathlib import Path
import re
import joblib

from web_verifier import corroboration_score, combine_with_model_score


def clean_text(text: str) -> str:
    text = str(text or "")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


class FakeNewsPredictor:
    def __init__(self, model_dir: str = None):
        project_root = Path(__file__).resolve().parents[1]
        self.model_dir = Path(model_dir) if model_dir else project_root / "models"
        self.model = None
        self.loaded = False
        self.load_error = None
        self.load()

    def load(self):
        try:
            model_path = self.model_dir / "fake_news_model.pkl"
            self.model = joblib.load(model_path)
            self.loaded = True
            self.load_error = None
        except Exception as error:
            self.loaded = False
            self.load_error = str(error)

    def predict(self, title: str, text: str) -> dict:
        title = clean_text(title)
        text = clean_text(text)

        if not title and not text:
            return {
                "verdict": "UNCERTAIN",
                "confidence": 0.0,
                "model_score": None,
                "web_score": None,
                "explanation": "Please enter a headline or article text.",
                "matched_sources": [],
                "sources_checked": 0,
                "web_available": False,
                "advice": "Enter a complete headline and article for better results.",
            }

        if not self.loaded:
            return {
                "verdict": "UNCERTAIN",
                "confidence": 0.0,
                "model_score": None,
                "web_score": None,
                "explanation": f"Model is not loaded: {self.load_error}",
                "matched_sources": [],
                "sources_checked": 0,
                "web_available": False,
                "advice": "Check whether models/fake_news_model.pkl exists in your repository.",
            }

        full_text = f"{title}. {text}" if title else text

        try:
            prob_fake = float(self.model.predict_proba([full_text])[0][1])
            prob_real = 1.0 - prob_fake
        except Exception:
            pred = int(self.model.predict([full_text])[0])
            prob_real = 0.25 if pred == 1 else 0.75

        web_result = corroboration_score(title, text)
        result = combine_with_model_score(prob_real, web_result)

        if result["verdict"] == "REAL":
            result["advice"] = "This looks likely to be real, but still verify important claims from trusted sources."
        elif result["verdict"] == "FAKE":
            result["advice"] = "This looks suspicious. Avoid sharing it until you verify it from reliable sources."
        else:
            result["advice"] = "The system is uncertain. Please verify the claim manually."

        return result
