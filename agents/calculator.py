from .base import BaseAgent
from configs import settings


class CalculatorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="CalculatorAgent",
            capabilities=["calculation"],
            version="1.0",
            description="Mathematical calculation agent that returns only numeric results",
            prompt_template="Calculate the following mathematical expression and return only the numeric result:\n\n{input}\n\nReturn only the number, no explanations."
        )

    def execute(self, input_text: str, client) -> str:
        prompt = self.prompt_template.format(input=input_text)
        response = client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0,  # Low temperature for precise calculations
            max_tokens=50
        )
        return response.choices[0].message.content.strip()
