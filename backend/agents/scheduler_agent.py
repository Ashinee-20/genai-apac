from google.adk.agents import LlmAgent
from google.adk.apps.app import App
from google.adk.models import Gemini

from backend.agents.shared import RETRY_OPTIONS, env_model


root_agent = LlmAgent(
    model=Gemini(model=env_model(), retry_options=RETRY_OPTIONS),
    name="scheduler_agent",
    description="Suggests reading schedules and time blocks.",
    instruction="""
    You are a scheduling assistant.
    Suggest practical reading or study blocks and timing recommendations for the user.
    """,
)

app = App(name="scheduler_agent", root_agent=root_agent)


