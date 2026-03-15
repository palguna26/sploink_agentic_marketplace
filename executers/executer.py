from typing import Dict, Any, Callable
from groq import Groq
from configs.settings import MODEL_NAME, DEFAULT_TEMPERATURE, DEFAULT_MAX_TOKENS
from colorama import init, Fore, Back, Style


class AgentExecutor:
    def __init__(self, client: Groq):
        self.client = client

    def execute(self, agent, user_input: str, intent_context: Dict[str, Any]) -> Dict[str, Any]:
        """Execute an agent with the given input and intent context."""
        # Format the prompt using agent's template
        base_prompt = agent.prompt_template.format(input=user_input)

        # Add intent context for better results
        context_str = self._format_intent_context(intent_context)
        full_prompt = f"{base_prompt}\n\nContext: {context_str}"

        # Call Groq API
        try:
            response = self.client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": full_prompt}],
                temperature=DEFAULT_TEMPERATURE,
                max_tokens=DEFAULT_MAX_TOKENS
            )
            result = response.choices[0].message.content.strip()
        except Exception as e:
            result = f"Error executing agent: {str(e)}"

        # Return structured result with metadata
        return {
            "agent_name": agent.name,
            "agent_version": getattr(agent, 'version', 'N/A'),
            "user_input": user_input,
            "intent_context": intent_context,
            "result": result,
            "model_used": MODEL_NAME,
            "temperature": DEFAULT_TEMPERATURE,
            "max_tokens": DEFAULT_MAX_TOKENS,
            "prompt_used": full_prompt
        }

    def _format_intent_context(self, intent_context: Dict[str, Any]) -> str:
        """Format the intent context into a readable string."""
        if not intent_context:
            return "No additional context provided."

        context_parts = []
        for key, value in intent_context.items():
            context_parts.append(f"{key}: {value}")

        return "; ".join(context_parts)


class CLI:
    def __init__(self, pipeline: Callable[[str], Dict[str, Any]]):
        self.pipeline = pipeline
        init(autoreset=True)  # Initialize colorama

    def display_welcome(self):
        """Show banner and available agents."""
        print(Fore.CYAN + Style.BRIGHT + "="*50)
        print(Fore.CYAN + Style.BRIGHT + "        Welcome to Sploink AI Assistant")
        print(Fore.CYAN + Style.BRIGHT + "="*50)
        print(Fore.YELLOW + "Available commands:")
        print(Fore.GREEN + "  /agents  - List all available agents")
        print(Fore.GREEN + "  /evolve  - Evolve agent capabilities")
        print(Fore.GREEN + "  /help    - Show this help message")
        print(Fore.GREEN + "  /quit    - Exit the application")
        print(Fore.YELLOW + "Or just type your query to interact with agents!")
        print(Fore.CYAN + Style.BRIGHT + "="*50)

    def process_command(self, cmd: str) -> bool:
        """Handle /commands. Return True to continue, False to exit."""
        cmd = cmd.strip().lower()
        if cmd == "/agents":
            self._show_agents()
        elif cmd == "/evolve":
            self._evolve_agents()
        elif cmd == "/help":
            self.display_welcome()
        elif cmd == "/quit":
            print(Fore.RED + "Goodbye!")
            return False
        else:
            print(Fore.RED + f"Unknown command: {cmd}")
        return True

    def run(self):
        """Main event loop with colored output."""
        self.display_welcome()
        while True:
            try:
                user_input = input(Fore.BLUE + "You: " + Style.RESET_ALL).strip()
                if not user_input:
                    continue

                if user_input.startswith("/"):
                    if not self.process_command(user_input):
                        break
                    continue

                # Process through pipeline
                result = self.pipeline(user_input)

                # Display results
                self._display_result(result)

            except KeyboardInterrupt:
                print(Fore.RED + "\nInterrupted. Type /quit to exit.")
            except EOFError:
                print(Fore.RED + "\nEOF received. Exiting.")
                break

    def _show_agents(self):
        """Show available agents."""
        print(Fore.GREEN + "Available Agents:")
        # This would need access to registry, but for now placeholder
        print(Fore.WHITE + "  - SummarizerAgentV1/V2")
        print(Fore.WHITE + "  - CalculatorAgent")
        print(Fore.WHITE + "  - TranslatorAgent")
        print(Fore.WHITE + "  - GeneralAgent")
        print(Fore.WHITE + "  - And more...")

    def _evolve_agents(self):
        """Placeholder for agent evolution."""
        print(Fore.YELLOW + "Agent evolution feature coming soon!")

    def _display_result(self, result: Dict[str, Any]):
        """Display the pipeline result clearly."""
        print(Fore.MAGENTA + "\n" + "="*40)
        print(Fore.MAGENTA + "INTENT ANALYSIS:")
        print(Fore.WHITE + f"  Action: {result.get('intent', {}).get('action', 'N/A')}")
        print(Fore.WHITE + f"  Capability: {result.get('intent', {}).get('capability', 'N/A')}")
        print(Fore.WHITE + f"  Confidence: {result.get('intent', {}).get('confidence', 'N/A')}")

        print(Fore.MAGENTA + "\nAGENT SELECTION:")
        print(Fore.WHITE + f"  Selected Agent: {result.get('agent_name', 'N/A')}")
        print(Fore.WHITE + f"  Version: {result.get('agent_version', 'N/A')}")
        if 'routing_reason' in result:
            print(Fore.WHITE + f"  Reasoning: {result['routing_reason']}")

        print(Fore.MAGENTA + "\nRESULT:")
        print(Fore.GREEN + result.get('result', 'No result'))

        print(Fore.MAGENTA + "="*40 + "\n")
