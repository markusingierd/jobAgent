"""
AI Client — abstraction layer supporting Anthropic (Claude) and Google Gemini.
Allows switching providers via config.AI_PROVIDER.
"""

import logging

log = logging.getLogger(__name__)


class AIClient:
    """Unified AI client that wraps Anthropic or Google Gemini."""

    def __init__(self, config):
        self.config = config
        self.provider = getattr(config, "AI_PROVIDER", "anthropic").lower()

        if self.provider == "gemini":
            from google import genai
            self.client = genai.Client(api_key=config.GEMINI_API_KEY)
        else:
            import anthropic
            self.client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)

    def generate(self, prompt: str, max_tokens: int = 1000) -> str:
        """Send a prompt and return the generated text."""
        if self.provider == "gemini":
            response = self.client.models.generate_content(
                model=self.config.AI_MODEL,
                contents=prompt,
                config={
                    "max_output_tokens": max_tokens,
                    "temperature": 0.7,
                },
            )
            return response.text.strip()
        else:
            response = self.client.messages.create(
                model=self.config.AI_MODEL,
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}],
            )
            return response.content[0].text.strip()
