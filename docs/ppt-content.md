# Prototype Submission Deck Content

## Slide 1. Participant Details
Participant Name:
Ashinee Kesanam

Problem Statement:
Build a Google-native multi-agent AI application that solves a real-world productivity problem using Google Cloud and Google AI.

## Slide 2. Brief about the idea
My AI News Updater is a Google-native multi-agent assistant that helps users stay updated with the latest AI news, convert important updates into action items, save notes automatically, and optionally schedule reading time on Google Calendar.

The product is designed for students, builders, developers, and professionals who want fast, organized AI news consumption without manually searching, summarizing, and planning follow-ups.

## Slide 3. Solution Overview
Problem addressed:
Users struggle to keep up with fast-moving AI news across multiple sources, and even when they discover relevant updates, they rarely turn them into actionable notes or planned follow-ups.

Approach:
We used a multi-agent design where each agent handles one responsibility: discovering updates, creating tasks, saving notes, and scheduling time.

How the solution works:
1. User enters a natural-language request.
2. Orchestrator agent interprets intent.
3. Research agent fetches and summarizes recent AI updates using Gemini.
4. Task agent converts updates into follow-up actions.
5. Notes agent stores structured notes in Firestore.
6. Scheduler agent creates a Google Calendar event only when scheduling intent is present.

Why this meets hackathon goals:
The solution demonstrates agent orchestration, Google Cloud integration, real-world utility, and an end-to-end working prototype ready for deployment.

## Slide 4. Opportunities / USP
How different is it from existing ideas:
Most news apps only aggregate content. My AI News Updater goes beyond aggregation by converting updates into structured actions, notes, and calendar workflows.

USP:
- Google-native multi-agent workflow
- One prompt handles discovery, summarization, note capture, and scheduling
- Clean real-world integration with Firestore, Vertex AI, and Google Calendar
- Built for productivity, not just passive reading

## Slide 5. List of Features
- AI news discovery and summarization
- Structured output with top updates and source links
- Action-item generation from important updates
- Automatic note saving in Firestore
- Optional Google Calendar scheduling for reading sessions
- Real-time workflow trace showing multi-agent execution
- Black-and-white minimal UI for demo clarity

## Slide 6. Process Flow Diagram / Use Case
User prompt
-> Orchestrator Agent
-> Research Agent gets latest AI updates
-> Task Agent creates follow-up tasks
-> Notes Agent stores summaries in Firestore
-> Scheduler Agent checks scheduling intent and optionally creates Calendar event
-> UI displays formatted result cards

Use case example:
"Give me today's top AI news, summarize 3 updates, save notes, and schedule 30 minutes tomorrow."

## Slide 7. Wireframes / Mock Diagrams
Screen 1:
Minimal landing page with input box, execute button, sample prompts, and status indicator.

Screen 2:
Formatted results dashboard showing:
- summary stats
- top updates
- action items
- saved notes
- calendar schedule status
- agent trace

Screen 3:
Calendar confirmation state with event-created badge and direct event link.

## Slide 8. Architecture Diagram
Frontend:
- HTML/CSS/JavaScript UI served by FastAPI

Backend:
- FastAPI API layer on Cloud Run

Agents:
- Orchestrator Agent
- Research Agent
- Task Agent
- Notes Agent
- Scheduler Agent

Google Services:
- Vertex AI / Gemini for summarization
- Firestore for notes, tasks, and workflow data
- Google Calendar API for reading session scheduling
- Cloud Run for deployment

Architecture flow:
UI -> FastAPI -> Orchestrator -> Sub-agents -> Firestore / Calendar / Vertex AI -> formatted response back to UI

## Slide 9. Technologies / Google Services
Google Cloud / AI stack used:
- Vertex AI with Gemini for intelligent summarization
- Firestore for persistent structured storage
- Google Calendar API for scheduling
- Cloud Run for scalable deployment
- Google ADK structure for agent packaging and A2A deployment readiness

Why this stack:
- Fast to prototype and production-friendly
- Scalable serverless backend
- Strong integration across Google ecosystem
- Clear story for judges: built with Google-native services end to end

## Slide 10. Snapshots of the prototype
Include screenshots of:
- Home screen with sample prompts
- Output screen with updates, notes, tasks, and schedule
- Calendar event created confirmation
- Firestore / GCP project screenshots if needed

Suggested caption:
The prototype demonstrates end-to-end execution from prompt to structured results and calendar action.

## Slide 11. Closing / Optional Demo Notes
Demo flow:
1. Open My AI News Updater
2. Click a sample prompt
3. Execute workflow
4. Show top updates and action items
5. Show saved notes
6. Show calendar event creation
7. Explain the multi-agent architecture and Google Cloud integrations

One-line pitch:
My AI News Updater is a Google-native multi-agent assistant that transforms fast-moving AI news into summaries, notes, follow-ups, and scheduled reading time.
