import os

from google.genai.types import HttpRetryOptions


RETRY_OPTIONS = HttpRetryOptions(initial_delay=1, max_delay=3, attempts=5)


def env_model(default: str = "gemini-2.5-flash") -> str:
    return os.getenv("MODEL", default)

