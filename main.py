#!/usr/bin/env python3
"""
Sploink AI Assistant - Main Orchestrator
"""

import os
from groq import Groq
from configs.settings import GROQ_API_KEY
from registry.agent_registry import AgentRegistry
from intent_parser.parser import IntentParser
from routers.router import Router
from executers.executer import AgentExecutor, CLI
from utils.helpers import colored_print

# Evolution demo toggle
ENABLE_EVOLUTION_DEMO = os.getenv("ENABLE_EVOLUTION_DEMO", "false").lower() == "true"


def create_pipeline(registry: AgentRegistry, intent_parser: IntentParser,
                   router: Router, executor: AgentExecutor):
    """Create the main processing pipeline function."""
    def pipeline(user_input: str) -> dict:
        """Process user input through the entire pipeline."""
        try:
            # Step 1: Parse intent
            intent = intent_parser.parse(user_input)

            # Step 2: Route to best agent
            agent, routing_metadata = router.route_with_metadata(intent)

            # Step 3: Execute agent
            intent_context = {
                "action": intent.action,
                "capability": intent.capability,
                "confidence": intent.confidence
            }
            execution_result = executor.execute(agent, user_input, intent_context)

            # Combine results
            result = {
                "intent": {
                    "action": intent.action,
                    "capability": intent.capability,
                    "confidence": intent.confidence,
                    "original_text": intent.original_text
                },
                "agent_name": execution_result["agent_name"],
                "agent_version": execution_result["agent_version"],
                "routing_reason": routing_metadata["reason"],
                "result": execution_result["result"],
                "user_input": user_input
            }

            return result

        except Exception as e:
            return {
                "error": f"Pipeline error: {str(e)}",
                "user_input": user_input
            }

    return pipeline


def main():
    """Main entry point."""
    try:
        # Initialize Groq client
        client = Groq(api_key=GROQ_API_KEY)

        # Initialize components
        registry = AgentRegistry()
        intent_parser = IntentParser(client)
        router = Router(registry)
        executor = AgentExecutor(client)

        # Create processing pipeline
        pipeline = create_pipeline(registry, intent_parser, router, executor)

        # Evolution demo
        if ENABLE_EVOLUTION_DEMO:
            colored_print("Evolution demo enabled!", "yellow")
            # Placeholder for evolution features
            pass

        # Initialize and run CLI
        cli = CLI(pipeline)
        cli.run()

    except Exception as e:
        colored_print(f"Failed to start application: {str(e)}", "red")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
