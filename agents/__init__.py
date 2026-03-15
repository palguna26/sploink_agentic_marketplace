from .base import BaseAgent
from .summarizer import SummarizerAgentV1, SummarizerAgentV2
from .calculator import CalculatorAgent
from .translator import TranslatorAgent
from .general import GeneralAgent

class SearchAgent:
    def __init__(self):
        self.name = "SearchAgent"
        self.capabilities = ["search", "query"]

class CalculateAgent:
    def __init__(self):
        self.name = "CalculateAgent"
        self.capabilities = ["calculate", "math"]

class WriteAgent:
    def __init__(self):
        self.name = "WriteAgent"
        self.capabilities = ["write", "generate"]

class ReadAgent:
    def __init__(self):
        self.name = "ReadAgent"
        self.capabilities = ["read", "analyze"]

class ExecuteAgent:
    def __init__(self):
        self.name = "ExecuteAgent"
        self.capabilities = ["execute", "run"]