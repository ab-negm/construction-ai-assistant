from .client import chat

SYSTEM_PROMPT = """You are a senior construction project risk manager certified in ISO 31000 risk management.
You produce clear, structured risk assessments for construction projects.
Always respond in clean Markdown using tables where appropriate."""


def assess_risk(
    project_type: str,
    location: str,
    budget: str,
    duration: str,
    description: str
) -> str:
    """Generate a risk assessment report for a construction project."""

    prompt = f"""Produce a professional risk assessment for the following construction project:

**Project Type:** {project_type}
**Location:** {location}
**Budget:** {budget}
**Duration:** {duration}
**Description:** {description}

Structure your report as follows:

## Executive Summary
A 2-3 sentence overview of the overall risk profile.

## Risk Register
Create a markdown table with columns:
| Risk ID | Risk Description | Category | Likelihood (1-5) | Impact (1-5) | Risk Score | Mitigation Strategy |

Include at least 8 relevant risks covering: financial, schedule, environmental, safety, regulatory, and supply chain categories.

## Top 3 Priority Risks
Expand on the three highest-scoring risks with detailed mitigation plans.

## Recommendations
5 concrete actions to reduce overall project risk."""

    return chat(
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=2000
    )
