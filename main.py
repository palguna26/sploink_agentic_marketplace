#!/usr/bin/env python3
"""
Sploink AI Assistant - Main Orchestrator
"""

import os
from typing import Dict, Any

from groq import Groq
from configs.settings import GROQ_API_KEY, ENABLE_EVOLUTION_DEMO
from registry.agent_registry import AgentRegistry
from intent_parser.parser import IntentParser
from routers.router import Router
from executor.executor import AgentExecutor
from cli.interface import CLI
from utils.helpers import colored_print

# Evolution demo toggle
# ENABLE_EVOLUTION_DEMO = os.getenv("ENABLE_EVOLUTION_DEMO", "false").lower() == "true"


def create_pipeline(
    registry: AgentRegistry,
    intent_parser: IntentParser,
    router: Router,
    executor: AgentExecutor,
    context: Dict[str, Any],
):
    """Create the main processing pipeline function."""

    def pipeline(user_input: str) -> dict:
        """Process user input through the entire pipeline."""
        evolution_mode = context.get("evolution_mode", False)

        # Step 1: Parse intent
        colored_print("📝 Step 1: Parsing Intent...", "cyan")
        intent = intent_parser.parse(user_input)
        colored_print(
            f"  Action: {intent.action}\n  Capability: {intent.capability}\n  Confidence: {intent.confidence}",
            "white",
        )

        # Step 2: Route to best agent
        colored_print("\n🔍 Step 2: Routing to Agent...", "cyan")
        agent, routing_metadata = router.route_with_metadata(intent, evolution_mode)

        # Step 3: Execute agent
        colored_print("\n⚡ Step 3: Executing Agent...", "cyan")
        colored_print(
            f"  Selected: {agent.name} (v{getattr(agent, 'version', 'N/A')})", "white"
        )

        intent_context = {
            "action": intent.action,
            "capability": intent.capability,
            "confidence": intent.confidence,
        }
        execution_result = executor.execute(agent, user_input, intent_context)

        if evolution_mode:
            colored_print("\n🧬 Evolution Mode Details:", "yellow")
            if "all_candidates" in routing_metadata:
                for candidate in routing_metadata["all_candidates"]:
                    colored_print(f"  - {candidate}", "white")
            colored_print(
                f"  Reason: {routing_metadata.get('reason', 'N/A')}", "white"
            )

        # Combine results
        result = {
            "intent": {
                "action": intent.action,
                "capability": intent.capability,
                "confidence": intent.confidence,
                "original_text": intent.original_text,
            },
            "agent_name": execution_result["agent_name"],
            "agent_version": execution_result["agent_version"],
            "routing_reason": routing_metadata["reason"],
            "result": execution_result["result"],
            "user_input": user_input,
        }

        return result

    return pipeline


def main():
    """Main entry point."""
    try:
        # Initialize Groq client
        client = Groq(api_key=GROQ_API_KEY)

        # Initialize components
        registry = AgentRegistry()
        intent_parser = IntentParser(client)
        router = Router(registry, verbose=True)
        executor = AgentExecutor(client)

        # Create shared pipeline context (used for evolution mode toggling)
        pipeline_context: Dict[str, Any] = {"evolution_mode": ENABLE_EVOLUTION_DEMO}
        pipeline = create_pipeline(registry, intent_parser, router, executor, pipeline_context)

        # Evolution demo
        if ENABLE_EVOLUTION_DEMO:
            colored_print("Evolution demo enabled!", "yellow")

        # Initialize and run CLI
        agent_names = [agent.name for agent in registry.list_all_agents()]
        cli = CLI(pipeline, agents=agent_names, context=pipeline_context)
        cli.run()

    except Exception as e:
        colored_print(f"Failed to start application: {str(e)}", "red")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
