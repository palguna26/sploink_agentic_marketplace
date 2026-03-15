from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseAgent(ABC):
    def __init__(self, name: str, capabilities: List[str], version: str, description: str, prompt_template: str):
        self.name = name
        self.capabilities = capabilities
        self.version = version
        self.description = description
        self.prompt_template = prompt_template

    @abstractmethod
    def execute(self, input_text: str, client) -> str:
        """Execute the agent's task using the provided Groq client."""
        pass

    def get_metadata(self) -> Dict[str, Any]:
        """Return metadata about the agent."""
        return {
            "name": self.name,
            "capabilities": self.capabilities,
            "version": self.version,
            "description": self.description,
            "prompt_template": self.prompt_template
        }
