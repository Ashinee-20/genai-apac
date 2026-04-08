import os

from google.adk.agents import LlmAgent
from google.adk.apps.app import App
from google.adk.models import Gemini

from backend.agents.shared import RETRY_OPTIONS, env_model


root_agent = LlmAgent(
    model=Gemini(model=env_model(), retry_options=RETRY_OPTIONS),
    name="research_agent",
    description="Finds recent AI news, trends, and papers and summarizes them clearly.",
    instruction="""
    You are the research and news agent for My AI News Updater.
    Read the user's topic, identify the most relevant recent AI news, trends, launches, or papers,
    and summarize them in concise bullet points.
    Focus on actionable outputs for a student, builder, or busy professional.
    """,
)

app = App(name="research_agent", root_agent=root_agent)


