from agents import SearchAgent, CalculateAgent, WriteAgent, ReadAgent, ExecuteAgent, SummarizerAgentV1, SummarizerAgentV2, CalculatorAgent, TranslatorAgent, GeneralAgent


class AgentRegistry:
    def __init__(self):
        self.agents = {}
        # Initialize with agents
        self.register_agent(SearchAgent())
        self.register_agent(CalculateAgent())
        self.register_agent(WriteAgent())
        self.register_agent(ReadAgent())
        self.register_agent(ExecuteAgent())
        self.register_agent(SummarizerAgentV1())
        self.register_agent(SummarizerAgentV2())
        self.register_agent(CalculatorAgent())
        self.register_agent(TranslatorAgent())
        self.register_agent(GeneralAgent())

    def register_agent(self, agent):
        self.agents[agent.name] = agent

    def get_agent(self, name):
        return self.agents.get(name)

    def get_agents_by_capability(self, capability):
        return [agent for agent in self.agents.values() if capability in agent.capabilities]

    def list_all_agents(self):
        return list(self.agents.values())
