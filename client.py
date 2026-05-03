import anthropic
import os

def get_client() -> anthropic.Anthropic:
    """Return an authenticated Anthropic client."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "ANTHROPIC_API_KEY environment variable is not set. "
            "Please add it to your .env file or export it in your shell."
        )
    return anthropic.Anthropic(api_key=api_key)


def chat(system: str, messages: list, max_tokens: int = 1500) -> str:
    """Generic wrapper around the Anthropic messages API."""
    client = get_client()
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=max_tokens,
        system=system,
        messages=messages
    )
    return response.content[0].text
