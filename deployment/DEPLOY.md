# Deploy Guide

## 1. Set project

```bash
gcloud config set project prompt-wars
```

## 2. Enable APIs

```bash
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable firestore.googleapis.com
gcloud services enable aiplatform.googleapis.com
gcloud services enable calendar-json.googleapis.com
```

## 3. Create Firestore database

```bash
gcloud firestore databases create --region=us-central1
```

## 4. Deploy the web app

```bash
gcloud run deploy prompt-wars-copilot --source . --region us-central1 --allow-unauthenticated --project prompt-wars
```

## 5. Optional ADK A2A deploy pattern

Example for one agent:

```bash
adk deploy cloud_run \
  --project prompt-wars \
  --region us-central1 \
  --service_name research-agent \
  --a2a \
  backend/agents
```

## 6. Replace A2A card URLs

Update these files with real Cloud Run URLs after deploy:

- `backend/agents/research_agent.card.json`
- `backend/agents/task_agent.card.json`
- `backend/agents/scheduler_agent.card.json`
- `backend/agents/notes_agent.card.json`

