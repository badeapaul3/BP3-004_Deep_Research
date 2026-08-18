"""Shared Gemini model configuration for every deep-research agent."""

import os

from agents import OpenAIChatCompletionsModel, set_tracing_disabled
from dotenv import load_dotenv
from openai import AsyncOpenAI


load_dotenv(override=True)

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
GEMINI_MODEL_NAME = os.getenv(
    "GEMINI_MODEL_NAME", "gemini-3.1-flash-lite"
).strip()

if not GEMINI_MODEL_NAME.startswith("gemini-"):
    raise RuntimeError(
        "GEMINI_MODEL_NAME must name a Gemini model (for example, "
        "'gemini-3.1-flash-lite')."
    )

google_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not google_api_key:
    raise RuntimeError(
        "Set GOOGLE_API_KEY (or GEMINI_API_KEY) before starting deep_research."
    )

gemini_client = AsyncOpenAI(
    base_url=GEMINI_BASE_URL,
    api_key=google_api_key,
)

gemini_model = OpenAIChatCompletionsModel(
    model=GEMINI_MODEL_NAME,
    openai_client=gemini_client,
)

# Agent traces are exported to OpenAI by default. This project deliberately uses
# only Gemini, so keep tracing local/off and avoid requiring an OpenAI API key.
set_tracing_disabled(True)
