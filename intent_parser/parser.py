from dataclasses import dataclass
import json
from groq import Groq

from configs import settings
from utils.helpers import format_json_safe


@dataclass
class Intent:
    action: str
    capability: str
    confidence: float
    original_text: str


class IntentParser:
    STANDARD_CAPABILITIES = {
        "summarization": "summarization",
        "calculation": "calculation",
        "translation": "translation",
        "general": "general",
    }

    CAPABILITY_ALIASES = {
        "summarize": "summarization",
        "summary": "summarization",
        "tl;dr": "summarization",
        "calculate": "calculation",
        "compute": "calculation",
        "math": "calculation",
        "+": "calculation",
        "-": "calculation",
        "*": "calculation",
        "/": "calculation",
        "translate": "translation",
        "translation": "translation",
        "convert language": "translation",
    }

    def __init__(self, groq_client: Groq):
        self.client = groq_client

    def _normalize_capability(self, capability: str, user_input: str) -> str:
        if not capability:
            return self._fallback_capability(user_input)

        capability = capability.lower().strip()
        if capability in self.STANDARD_CAPABILITIES:
            return capability

        if capability in self.CAPABILITY_ALIASES:
            return self.CAPABILITY_ALIASES[capability]

        # try to find keyword in user_input
        return self._fallback_capability(user_input)

    def _fallback_capability(self, user_input: str) -> str:
        text = user_input.lower()
        for alias, standard in self.CAPABILITY_ALIASES.items():
            if alias in text:
                return standard
        return "general"

    def parse(self, user_input: str) -> Intent:
        try:
            response = self.client.chat.completions.create(
                model=settings.MODEL_NAME,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Extract the user's intent from the input text. "
                            "Return a JSON object with the following fields: "
                            "'action' (string: the main action the user wants to perform), "
                            "'capability' (string: one of [summarization, calculation, translation, general]), "
                            "'confidence' (float between 0 and 1: how confident you are in the extraction). "
                            "Be precise and only return valid JSON."
                        )
                    },
                    {"role": "user", "content": user_input}
                ],
                temperature=0.1,
                max_tokens=200,
            )
            content = response.choices[0].message.content.strip()
            data = format_json_safe(content)

            action = data.get("action", "unknown") if data else "unknown"
            raw_capability = data.get("capability", "") if data else ""
            capability = self._normalize_capability(raw_capability, user_input)
            confidence = float(data.get("confidence", 0.0)) if data else 0.0

            return Intent(
                action=action,
                capability=capability,
                confidence=confidence,
                original_text=user_input,
            )
        except Exception:
            return Intent(
                action="unknown",
                capability="general",
                confidence=0.0,
                original_text=user_input,
            )
