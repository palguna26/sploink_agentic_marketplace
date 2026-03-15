from .base import BaseAgent
from configs import settings


class TranslatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="TranslatorAgent",
            capabilities=["translation"],
            version="1.0",
            description="Translation agent that translates text to English",
            prompt_template="Translate the following text to English. If it's already in English, return it as is:\n\n{input}\n\nProvide only the translated text."
        )

    def execute(self, input_text: str, client) -> str:
        prompt = self.prompt_template.format(input=input_text)
        response = client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,  # Low temperature for accurate translation
            max_tokens=500
        )
        return response.choices[0].message.content.strip()
