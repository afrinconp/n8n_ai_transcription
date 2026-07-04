# AI Engineer Challenge Submission Package

This package answers the FulcrumLATAM / Main Street AI Advisors AI Engineer test.

## Contents
- `docs/architecture.md`: solution architecture, data flow, integrations, assumptions, audit and error handling.
- `cost_estimate.xlsx`: recurring monthly cost sheet for 20+ meetings/month with variable scaling.
- `poc/generate_deck.py`: local proof of concept that ingests a transcript and outputs a PowerPoint deck.
- `poc/sample_transcript.txt`: sample meeting transcript for testing.
- `outputs/sample_meeting_deck.pptx`: generated POC deck.
- `docs/client_documentation.md`: non-technical documentation.
- `docs/team_documentation.md`: technical documentation.
- `n8n_workflow_export.json`: structured workflow export/mockup for n8n.

## Quick demo
```bash
pip install python-pptx
python poc/generate_deck.py --transcript poc/sample_transcript.txt --output outputs/sample_meeting_deck.pptx
```

## Scope note
This is intentionally scoped as a two-hour POC. It demonstrates the flow and handoff points, not production styling or full enterprise security.
