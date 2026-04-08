from google.adk.agents import LlmAgent
from google.adk.apps.app import App
from google.adk.models import Gemini

from backend.agents.shared import RETRY_OPTIONS, env_model


root_agent = LlmAgent(
    model=Gemini(model=env_model(), retry_options=RETRY_OPTIONS),
    name="task_agent",
    description="Turns news and research outcomes into actionable tasks.",
    instruction="""
    You convert user intent and news or research summaries into practical tasks.
    Keep tasks short, concrete, and prioritized.
    """,
)

app = App(name="task_agent", root_agent=root_agent)


