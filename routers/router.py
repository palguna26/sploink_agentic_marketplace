from typing import Optional, Tuple, Dict, Any
from registry.agent_registry import AgentRegistry
from intent_parser.parser import Intent
from utils.helpers import extract_version_number, colored_print


class Router:
    # Alias mapping for common variations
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

    def __init__(self, registry: AgentRegistry, verbose: bool = True):
        self.registry = registry
        self.verbose = verbose

    def _normalize_capability(self, capability: str) -> str:
        if not capability:
            return "general"
        cap = capability.lower().strip()
        return self.CAPABILITY_ALIASES.get(cap, cap)

    def _log(self, message: str) -> None:
        if self.verbose:
            colored_print(message, "cyan")

    def route(self, intent: Intent) -> Optional[object]:
        """Find the best agent for the given intent."""
        capability = self._normalize_capability(intent.capability)
        matching_agents = self.registry.get_agents_by_capability(capability)

        if not matching_agents:
            return self.registry.get_agent("GeneralAgent")

        sorted_agents = sorted(
            matching_agents,
            key=lambda agent: extract_version_number(getattr(agent, "version", "0")),
            reverse=True,
        )
        return sorted_agents[0]

    def route_with_metadata(self, intent: Intent, evolution_mode: bool = False) -> Tuple[Optional[object], Dict[str, Any]]:
        """Find the best agent and return with reasoning metadata."""
        capability = self._normalize_capability(intent.capability)
        self._log(f"🔍 Step 2: Routing to Agent...\n  Looking for capability: '{capability}'")

        matching_agents = self.registry.get_agents_by_capability(capability)
        reasoning = {
            "capability": capability,
            "matching_agents_count": len(matching_agents),
            "selected_agent": None,
            "reason": "",
        }

        if not matching_agents:
            general_agent = self.registry.get_agent("GeneralAgent")
            reasoning["selected_agent"] = general_agent.name if general_agent else None
            reasoning["reason"] = "No agents found for capability, using general fallback"
            self._log(f"  Found 0 agents for '{capability}'. Falling back to GeneralAgent.")
            return general_agent, reasoning

        sorted_agents = sorted(
            matching_agents,
            key=lambda agent: extract_version_number(getattr(agent, "version", "0")),
            reverse=True,
        )

        self._log(f"  Found {len(sorted_agents)} agent(s) for {capability}:")
        for agent in sorted_agents:
            self._log(f"    - {agent.name} (v{getattr(agent, 'version', 'N/A')})")

        # For summarization, respect evolution_mode flag
        if capability == "summarization" and not evolution_mode:
            best_agent = sorted_agents[-1]  # Use lowest version (V1)
            reason_suffix = "[evolution demo disabled, using V1]"
        else:
            best_agent = sorted_agents[0]  # Use highest version
            reason_suffix = "[highest version]"

        reasoning["selected_agent"] = best_agent.name
        reasoning["reason"] = (
            f"Selected {best_agent.name} (v{getattr(best_agent, 'version', 'N/A')}) "
            f"{reason_suffix}"
        )
        reasoning["all_candidates"] = [agent.name for agent in sorted_agents]

        self._log(f"  Selected: {best_agent.name} (v{getattr(best_agent, 'version', 'N/A')}) {reason_suffix}\n")

        return best_agent, reasoning
