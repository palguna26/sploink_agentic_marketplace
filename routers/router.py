from typing import Optional, Tuple, Dict, Any
from registry.agent_registry import AgentRegistry
from intent_parser.parser import Intent


class Router:
    def __init__(self, registry: AgentRegistry):
        self.registry = registry

    def route(self, intent: Intent) -> Optional[object]:
        """Find the best agent for the given intent."""
        capability = intent.capability
        matching_agents = self.registry.get_agents_by_capability(capability)

        if not matching_agents:
            # Fallback to general agent
            general_agent = self.registry.get_agent("GeneralAgent")
            return general_agent

        # Sort by version (highest first)
        # Assuming version is in format "major.minor" like "1.0", "2.1"
        def version_key(agent):
            try:
                major, minor = map(int, agent.version.split('.'))
                return major * 1000 + minor  # Simple versioning
            except (ValueError, AttributeError):
                return 0  # Default for agents without version

        sorted_agents = sorted(matching_agents, key=version_key, reverse=True)
        return sorted_agents[0]

    def route_with_metadata(self, intent: Intent) -> Tuple[Optional[object], Dict[str, Any]]:
        """Find the best agent and return with reasoning metadata."""
        capability = intent.capability
        matching_agents = self.registry.get_agents_by_capability(capability)

        reasoning = {
            "capability": capability,
            "matching_agents_count": len(matching_agents),
            "selected_agent": None,
            "reason": ""
        }

        if not matching_agents:
            general_agent = self.registry.get_agent("GeneralAgent")
            reasoning["selected_agent"] = general_agent.name if general_agent else None
            reasoning["reason"] = "No agents found for capability, using general fallback"
            return general_agent, reasoning

        # Sort by version
        def version_key(agent):
            try:
                major, minor = map(int, agent.version.split('.'))
                return major * 1000 + minor
            except (ValueError, AttributeError):
                return 0

        sorted_agents = sorted(matching_agents, key=version_key, reverse=True)
        best_agent = sorted_agents[0]

        reasoning["selected_agent"] = best_agent.name
        reasoning["reason"] = f"Selected highest version agent from {len(matching_agents)} matches"
        reasoning["all_candidates"] = [agent.name for agent in sorted_agents]

        return best_agent, reasoning
