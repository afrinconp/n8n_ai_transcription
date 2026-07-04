from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

TRANSCRIPT_PATH = Path(__file__).with_name("synthetic_retail_ai_transcript.txt")
OUTPUT_PATH = Path(__file__).resolve().parents[1] / "outputs" / "brightlane_meeting_deck.pptx"

# In production, replace this deterministic extraction with:
# 1) transcription API if no transcript exists
# 2) LLM call returning strict JSON
# 3) evidence-linked validation before rendering slides
SUMMARY = {
    "executive_summary": "BrightLane Retail needs a practical AI workflow that converts recorded leadership and operations meetings into an auditable summary package. Phase one should focus on internal reporting and meeting intelligence, not customer-facing automation. The output should include an executive summary, objectives, business-oriented actions, next steps, and an editable deck reviewed by Marcus or Sarah before distribution.",
    "objectives": [
        "Cut weekly leadership reporting time by at least 50%.",
        "Improve prioritization by linking recommendations to transcript evidence and operational context.",
        "Keep the workflow simple, affordable, and maintainable for a lean operations team."
    ],
    "actions": [
        "Pilot the workflow on three historical leadership or operations meetings.",
        "Standardize the intake folder and naming convention for recordings, transcripts, reports, and store notes.",
        "Add a mandatory human review step before sharing the deck or email broadly."
    ],
    "next_steps": [
        "Connect Google Drive intake and output folders.",
        "Generate structured JSON summaries from transcripts.",
        "Create editable deck and email drafts.",
        "Post a Slack notification when the package is ready.",
        "Log source links, costs, reviewer status, and failures."
    ]
}

def add_title(slide, title, subtitle=None):
    tx = slide.shapes.title
    tx.text = title
    tx.text_frame.paragraphs[0].font.size = Pt(32)
    tx.text_frame.paragraphs[0].font.bold = True
    if subtitle:
        box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(8.8), Inches(1.0))
        p = box.text_frame.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(80, 80, 80)

def add_bullets(slide, title, bullets):
    slide.shapes.title.text = title
    body = slide.shapes.placeholders[1].text_frame
    body.clear()
    for i, bullet in enumerate(bullets):
        p = body.paragraphs[0] if i == 0 else body.add_paragraph()
        p.text = bullet
        p.level = 0
        p.font.size = Pt(20)

def build_deck():
    transcript = TRANSCRIPT_PATH.read_text(encoding="utf-8")
    prs = Presentation()
    s = prs.slides.add_slide(prs.slide_layouts[0])
    add_title(s, "BrightLane Retail AI Meeting Automation", "POC generated from synthetic_retail_ai_transcript.txt")

    s = prs.slides.add_slide(prs.slide_layouts[1])
    add_bullets(s, "Executive Summary", [SUMMARY["executive_summary"]])

    s = prs.slides.add_slide(prs.slide_layouts[1])
    add_bullets(s, "3 High-Level Objectives", SUMMARY["objectives"])

    s = prs.slides.add_slide(prs.slide_layouts[1])
    add_bullets(s, "3 Actionable Items", SUMMARY["actions"])

    s = prs.slides.add_slide(prs.slide_layouts[1])
    add_bullets(s, "Next Steps", SUMMARY["next_steps"])

    s = prs.slides.add_slide(prs.slide_layouts[1])
    add_bullets(s, "Audit & Human Review", [
        "Store transcript, generated JSON, deck, and source links under one run_id.",
        "Every recommendation must include transcript evidence or supporting data.",
        "Marcus or Sarah approves before leadership distribution.",
        "Errors surface in Slack and the audit log instead of failing silently."
    ])

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUTPUT_PATH)
    print(f"Wrote {OUTPUT_PATH}")

if __name__ == "__main__":
    build_deck()
