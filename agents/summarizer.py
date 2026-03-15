from .base import BaseAgent
from configs import settings


class SummarizerAgentV1(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SummarizerAgentV1",
            capabilities=["summarization"],
            version="1.0",
            description="Basic summarization agent that provides concise paragraph summaries",
            prompt_template="Summarize the following text in a concise paragraph:\n\n{input}"
        )

    def execute(self, input_text: str, client) -> str:
        prompt = self.prompt_template.format(input=input_text)
        response = client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=300
        )
        return response.choices[0].message.content.strip()


class SummarizerAgentV2(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SummarizerAgentV2",
            capabilities=["summarization"],
            version="2.0",
            description="Advanced summarization agent with key bullet points",
            prompt_template="Summarize the following text with key bullet points:\n\n{input}\n\nProvide a brief overview followed by bullet points of main ideas."
        )

    def execute(self, input_text: str, client) -> str:
        prompt = self.prompt_template.format(input=input_text)
        response = client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=500
        )
        return response.choices[0].message.content.strip()
