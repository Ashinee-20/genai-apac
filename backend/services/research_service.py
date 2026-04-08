from __future__ import annotations

import json
from typing import Any

from backend.config import get_settings
from backend.models.workflow import UpdateItem

try:
    from google import genai
    from google.genai import errors as genai_errors
except ImportError:  # pragma: no cover
    genai = None
    genai_errors = None


class ResearchService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.client = None
        if self.settings.app_mode == "google" and genai is not None:
            self.client = genai.Client(
                vertexai=True,
                project=self.settings.google_cloud_project,
                location=self.settings.google_cloud_location,
            )

    def summarize_latest_updates(self, query: str) -> list[UpdateItem]:
        if self.client is None:
            return self._mock_updates()

        prompt = (
            "You are an AI news research agent. The user asked: "
            f"{query}\n"
            "Return exactly 3 recent AI news or research updates as valid JSON only. "
            "Return a JSON array of objects with keys: title, source, summary, url. "
            "Each summary must be 2 short sentences. Do not wrap the JSON in markdown fences."
        )

        models_to_try = [self.settings.model]
        if self.settings.fallback_model and self.settings.fallback_model != self.settings.model:
            models_to_try.append(self.settings.fallback_model)

        last_error: Exception | None = None
        for model_name in models_to_try:
            try:
                response = self.client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                )
                text = (getattr(response, "text", "") or "").strip()
                parsed = self._parse_updates(text)
                return parsed or [
                    UpdateItem(
                        title=f"Gemini news briefing via {model_name}",
                        source="Vertex AI",
                        summary=text[:280] if text else "Generated summary from Vertex AI.",
                        url="https://cloud.google.com/vertex-ai",
                    )
                ]
            except Exception as exc:
                last_error = exc
                if not self._is_retryable_quota_error(exc):
                    raise

        if last_error is not None:
            raise last_error
        return self._mock_updates()

    def _parse_updates(self, text: str) -> list[UpdateItem]:
        if not text:
            return []

        cleaned = text.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

        try:
            data: Any = json.loads(cleaned)
        except json.JSONDecodeError:
            start = cleaned.find("[")
            end = cleaned.rfind("]")
            if start == -1 or end == -1 or end <= start:
                return []
            try:
                data = json.loads(cleaned[start : end + 1])
            except json.JSONDecodeError:
                return []

        if not isinstance(data, list):
            return []

        items: list[UpdateItem] = []
        for entry in data[:3]:
            if not isinstance(entry, dict):
                continue
            items.append(
                UpdateItem(
                    title=str(entry.get("title", "Untitled update")).strip(),
                    source=str(entry.get("source", "Unknown source")).strip(),
                    summary=str(entry.get("summary", "No summary available.")).strip(),
                    url=str(entry.get("url", "https://cloud.google.com/vertex-ai")).strip(),
                )
            )
        return items

    def _is_retryable_quota_error(self, exc: Exception) -> bool:
        if genai_errors is not None and isinstance(exc, genai_errors.ClientError):
            message = str(exc)
            return "429" in message or "RESOURCE_EXHAUSTED" in message
        message = str(exc)
        return "429" in message or "RESOURCE_EXHAUSTED" in message

    def _mock_updates(self) -> list[UpdateItem]:
        return [
            UpdateItem(
                title="OpenAI, Google, and Anthropic push new multimodal AI updates",
                source="AI News",
                summary="Summarizes the latest movement in multimodal AI products and why it matters for builders and students.",
                url="https://news.google.com/",
            ),
            UpdateItem(
                title="Agent ecosystems and copilots become more production-ready",
                source="Tech Briefing",
                summary="Highlights how agentic workflows are moving from demos to practical productivity tools.",
                url="https://cloud.google.com/vertex-ai",
            ),
            UpdateItem(
                title="AI hardware and model launches continue to accelerate",
                source="Daily Roundup",
                summary="Tracks how new model releases and AI-focused devices are shaping the developer landscape.",
                url="https://blog.google/",
            ),
        ]
