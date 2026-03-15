from dataclasses import dataclass
import json
from groq import Groq


@dataclass
class Intent:
    action: str
    capability: str
    confidence: float
    original_text: str


class IntentParser:
    def __init__(self, groq_client: Groq):
        self.client = groq_client

    def parse(self, user_input: str) -> Intent:
        try:
            response = self.client.chat.completions.create(
                model="llama3-8b-8192",  # Using a common Groq model; adjust as needed
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Extract the user's intent from the input text. "
                            "Return a JSON object with the following fields: "
                            "'action' (string: the main action the user wants to perform), "
                            "'capability' (string: the capability or feature involved), "
                            "'confidence' (float between 0 and 1: how confident you are in the extraction). "
                            "Be precise and only return valid JSON."
                        )
                    },
                    {"role": "user", "content": user_input}
                ],
                temperature=0.1,  # Low temperature for consistent parsing
                max_tokens=200
            )
            content = response.choices[0].message.content.strip()
            # Remove any markdown code blocks if present
            if content.startswith("```json"):
                content = content[7:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()
            
            data = json.loads(content)
            return Intent(
                action=data.get('action', 'unknown'),
                capability=data.get('capability', 'unknown'),
                confidence=float(data.get('confidence', 0.0)),
                original_text=user_input
            )
        except json.JSONDecodeError:
            # If JSON parsing fails, return a default intent
            return Intent(
                action='unknown',
                capability='unknown',
                confidence=0.0,
                original_text=user_input
            )
        except Exception as e:
            # Handle any other errors (API errors, etc.) gracefully
            return Intent(
                action='error',
                capability='error',
                confidence=0.0,
                original_text=user_input
            )
