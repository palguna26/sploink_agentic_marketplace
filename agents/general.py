from .base import BaseAgent
from configs import settings


class GeneralAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="GeneralAgent",
            capabilities=["general"],
            version="1.0",
            description="General fallback agent for any query",
            prompt_template="You are a helpful general assistant. Respond to the following query:\n\n{input}\n\nProvide a helpful and informative response."
        )

    def execute(self, input_text: str, client) -> str:
        prompt = self.prompt_template.format(input=input_text)
        response = client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,  # Balanced temperature for general responses
            max_tokens=1000
        )
        return response.choices[0].message.content.strip()
