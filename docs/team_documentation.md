# Part 4B - Team Documentation

## Local POC setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install python-pptx
cd poc
python generate_deck.py
```

Input transcript: `poc/synthetic_retail_ai_transcript.txt`  
Output deck: `outputs/brightlane_meeting_deck.pptx`

## Production structure
- `intake/`: raw recordings, transcripts, weekly reports, store notes.
- `processing/`: normalized transcripts and extracted metadata.
- `outputs/`: generated decks, email drafts, JSON summaries.
- `logs/`: workflow run logs, API usage, validation errors.

## Environment variables and secrets
Store secrets in n8n credentials or a cloud secrets manager, not in code.

Required secrets:
- `OPENAI_API_KEY`
- `GOOGLE_SERVICE_ACCOUNT_JSON` or OAuth credentials
- `SLACK_BOT_TOKEN`

## Recommended LLM contract
The model should return JSON with this shape:
```json
{
  "executive_summary": "...",
  "objectives": ["...", "...", "..."],
  "action_items": [
    {"task": "...", "owner": "...", "evidence": "...", "priority": "High"}
  ],
  "next_steps": ["..."],
  "risks": ["..."],
  "assumptions": ["..."]
}
```

## Troubleshooting
- Missing recording/transcript: stop the workflow, log `MISSING_INPUT`, and notify the uploader.
- Low transcript quality: request manual review or rerun transcription.
- JSON parsing failure: retry once with a stricter repair prompt, then fail safely.
- Hallucinated action items: require transcript evidence for every action item.
- Duplicate action items: deduplicate by owner, topic, and due date.
- Slide generation failure: keep the JSON summary and notify that deck generation failed.

## Monitoring
Track:
- number of meetings processed
- average processing time
- transcription minutes
- LLM input/output tokens
- cost per meeting
- error rate by step
- approval status and reviewer edits

## Recommended extension
Phase two can analyze Gorgias support tickets, categorize recurring themes, and draft customer responses for review. Auto-send should only be enabled for very low-risk categories after policy retrieval and QA are in place.
