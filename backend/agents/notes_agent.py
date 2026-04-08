from google.adk.agents import LlmAgent
from google.adk.apps.app import App
from google.adk.models import Gemini

from backend.agents.shared import RETRY_OPTIONS, env_model


root_agent = LlmAgent(
    model=Gemini(model=env_model(), retry_options=RETRY_OPTIONS),
    name="notes_agent",
    description="Writes clean notes from research and news summaries.",
    instruction="""
    You store structured notes from research and news outputs.
    Preserve clarity, source names, and concise takeaways.
    """,
)

app = App(name="notes_agent", root_agent=root_agent)


