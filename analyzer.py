from .client import chat

SYSTEM_PROMPT = """You are an expert construction contracts analyst with 20 years of experience.
You review construction documents and extract structured, actionable intelligence.
Always respond in clean Markdown with clear headings."""


def analyze_document(document_text: str) -> str:
    """Analyze a construction document and return a structured breakdown."""
    prompt = f"""Analyze the following construction document and provide a structured report covering:

1. **Key Parties & Roles** — Who is involved and their responsibilities
2. **Scope of Work** — What is being built or delivered
3. **Critical Deadlines & Milestones** — Any dates or time-bound obligations
4. **Financial Terms** — Payment schedules, penalties, retentions, variations
5. **Key Risks & Red Flags** — Clauses that could expose either party to risk
6. **Recommended Actions** — What should be done before signing or proceeding

If any section is not covered in the document, state "Not specified in document."

Document:
---
{document_text}
---"""

    return chat(
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}]
    )
