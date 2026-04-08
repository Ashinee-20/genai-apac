import os

from google.adk.agents import LlmAgent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.apps.app import App
from google.adk.models import Gemini

from backend.agents.shared import RETRY_OPTIONS, env_model


research_agent = RemoteA2aAgent(
    name="research_agent",
    description="Remote agent for paper discovery and summarization.",
    agent_card=os.path.join(
        os.path.dirname(__file__),
        "research_agent.card.json",
    ),
)

task_agent = RemoteA2aAgent(
    name="task_agent",
    description="Remote agent for task creation.",
    agent_card=os.path.join(
        os.path.dirname(__file__),
        "task_agent.card.json",
    ),
)

scheduler_agent = RemoteA2aAgent(
    name="scheduler_agent",
    description="Remote agent for scheduling.",
    agent_card=os.path.join(
        os.path.dirname(__file__),
        "scheduler_agent.card.json",
    ),
)

notes_agent = RemoteA2aAgent(
    name="notes_agent",
    description="Remote agent for structured notes.",
    agent_card=os.path.join(
        os.path.dirname(__file__),
        "notes_agent.card.json",
    ),
)

root_agent = LlmAgent(
    model=Gemini(model=env_model(), retry_options=RETRY_OPTIONS),
    name="orchestrator_agent",
    description="Routes user requests across My AI News Updater sub-agents.",
    instruction="""
    You are the orchestrator for My AI News Updater, a Google-native multi-agent productivity copilot.
    Understand the user request, then coordinate among:
    - research_agent
    - task_agent
    - scheduler_agent
    - notes_agent
    When useful, transfer to one or more sub-agents and combine the outputs into a clean answer.
    """,
    sub_agents=[research_agent, task_agent, scheduler_agent, notes_agent],
)

app = App(name="orchestrator_agent", root_agent=root_agent)


