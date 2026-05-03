from .client import chat

SYSTEM_PROMPT = """You are a certified Health & Safety officer specialising in construction sites.
You produce detailed, compliant safety checklists following international standards (ISO 45001, OSHA).
Always respond in clean Markdown with checkboxes."""


def generate_safety_checklist(
    work_activities: list[str],
    num_workers: int,
    site_notes: str
) -> str:
    """Generate a tailored construction site safety checklist."""

    activities_str = ", ".join(work_activities)

    prompt = f"""Generate a comprehensive construction site safety checklist for:

**Work Activities:** {activities_str}
**Number of Workers:** {num_workers}
**Special Site Conditions:** {site_notes if site_notes else "None specified"}

Structure the checklist with the following sections, using Markdown checkboxes (- [ ]):

## Pre-Work Site Inspection
## Personal Protective Equipment (PPE)
## Equipment & Machinery Checks
## Activity-Specific Safety Checks
(Create subsections for each work activity listed above)
## Emergency Procedures
## End-of-Day Checks

After the checklist, add a **Regulatory References** section listing the relevant standards and regulations that apply to these activities."""

    return chat(
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=2000
    )
