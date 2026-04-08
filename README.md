# Prompt Wars Copilot

A Google-native multi-agent hackathon prototype for research discovery, task planning, scheduling, and note capture.

## What this project includes

- Google ADK-style agent package structure
- FastAPI backend for demo-friendly execution
- Simple black-and-white web UI
- Firestore, Gemini, and Google Calendar integration with mock fallbacks
- Cloud Run deployment files
- Remote A2A agent metadata for sub-agents

## Architecture

- `orchestrator_agent`: routes work to sub-agents
- `research_agent`: finds and summarizes papers
- `task_agent`: stores actionable tasks
- `scheduler_agent`: proposes or creates calendar events
- `notes_agent`: stores structured notes

## Project structure

```text
backend/
  agents/
  models/
  routes/
  services/
frontend/
deployment/
requirements.txt
Dockerfile
README.md
```

## Quick start

1. Create a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy the env template:

```bash
copy .env.example .env
```

4. Start the API:

```bash
uvicorn backend.main:app --reload
```

5. Open:

```text
http://127.0.0.1:8000
```

## Run modes

- `APP_MODE=mock`
  - Runs without GCP credentials
  - Returns demo-ready outputs
- `APP_MODE=google`
  - Uses Vertex AI, Firestore, and Calendar when configured

## Environment variables

See `.env.example`.

## ADK local run

If you want to use the ADK UI locally after installing `google-adk`:

```bash
adk web --allow_origins "regex:https://.*\\.cloudshell\\.dev"
```

## ADK A2A app folders

Deployable agent folders are included in:

- `adk_apps/orchestrator_agent`
- `adk_apps/research_agent`
- `adk_apps/task_agent`
- `adk_apps/scheduler_agent`
- `adk_apps/notes_agent`

Example deploy:

```bash
adk deploy cloud_run \
  --project prompt-wars \
  --region us-central1 \
  --service_name research-agent \
  --a2a \
  adk_apps/research_agent
```

## Cloud Run deploy

```bash
gcloud run deploy prompt-wars-copilot ^
  --source . ^
  --region us-central1 ^
  --allow-unauthenticated ^
  --project prompt-wars
```

## What you still need to do

- Create or confirm your GCP project is `prompt-wars`
- Enable Firestore, Cloud Run, Vertex AI, Calendar API
- Create a service account with the required roles
- Fill `.env`
- Deploy and paste the Cloud Run URL in the submission form
- Upload your PPT and demo video

## Submission checklist

- Cloud Run deployment link
- GitHub repository link
- Final PPT PDF
- Demo video link
