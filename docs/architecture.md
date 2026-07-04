# Part 1 - Solution Architecture

## Scope assumption
The POC focuses on BrightLane Retail's phase-one need from the transcript: internal meeting intelligence and weekly leadership reporting. It does not auto-send customer messages. Customer support triage is listed as phase two because Sarah and Tina emphasized brand-risk and human control.

## Core dataflow

```text
Google Meet / Zoom recording + transcript
        |
        v
Google Drive Intake Folder
        |
        v
n8n workflow trigger or scheduled poll
        |
        +--> Validate required files and naming convention
        +--> Store raw recording/transcript with run_id
        |
        v
Transcription / transcript normalization
        |
        v
LLM extraction and synthesis
        |  - executive summary
        |  - 3 high-level objectives
        |  - 3 business-oriented action items
        |  - next steps
        |  - risks, assumptions, evidence snippets
        v
Deck and email draft generation
        |
        v
Google Drive Output Folder + Slack notification
        |
        v
Human review by Marcus/Sarah before distribution
        |
        v
Audit log: source links, output links, reviewer, status, costs, errors
```

## Components

| Layer | Component | Recommended tool | Why |
|---|---|---|---|
| Ingestion | Shared intake folder | Google Drive | BrightLane already uses Google Workspace, and Sarah prefers simple, maintainable tools. |
| Trigger/orchestration | n8n | Fast POC, visible workflow, simple error branches, easy Slack/Drive/API integrations. |
| Transcription | OpenAI audio transcription or Google Speech-to-Text | API-based, no model hosting, variable cost scales with meeting minutes. |
| Preprocessing | Python | Cleans transcript, extracts speaker/time blocks, validates minimum quality. |
| AI inference | OpenAI GPT model | Generates structured JSON for summary, objectives, action items, next steps, and evidence. |
| Formatting | Python + Google Slides API or python-pptx for POC | Produces editable presentation; POC uses PowerPoint for portability. |
| Storage | Google Drive + optional Cloud Storage | Keeps raw inputs, generated outputs, and audit logs traceable. |
| Delivery | Slack + email draft | BrightLane requested Slack notification and email-first consumption. |
| Audit | Google Sheet / database table | Low-cost traceability: run_id, source files, outputs, status, reviewer, token/minute usage, errors. |

## Integration points
- Google Drive webhook or n8n scheduled folder poll detects a new meeting package.
- Transcription API runs only when transcript is missing or quality is low.
- LLM call returns strict JSON, not free-form text, to reduce formatting errors.
- Deck generation reads the JSON output and fills a template.
- Slack posts only a link to the draft package, not the full summary.
- Human reviewer approves before leadership distribution.

## Why this architecture fits the transcript
- BrightLane has no internal engineering team, so n8n plus Google Drive lowers operational complexity.
- The budget target is under $1,500/month, so the design avoids a large custom platform.
- Sarah asked for explainability, so every recommendation should include supporting evidence from the transcript or uploaded documents.
- Marcus wants dependable weekly reporting, so the first workflow is narrow and repeatable.
- Tina's customer-support automation is intentionally deferred to phase two because customer-facing output needs stronger policy retrieval, brand checks, and QA.
