from typing import Callable, Dict, Any, Iterable
from colorama import init, Fore, Style


class CLI:
    def __init__(
        self,
        pipeline: Callable[[str], Dict[str, Any]],
        agents: Iterable[str] = None,
        context: Dict[str, Any] = None,
    ):
        self.pipeline = pipeline
        self.agents = list(agents) if agents is not None else []
        self.context = context or {}
        init(autoreset=True)

    def display_welcome(self) -> None:
        print(Fore.CYAN + Style.BRIGHT + "=" * 50)
        print(Fore.CYAN + Style.BRIGHT + "        Welcome to Agentic Marketplace")
        print(Fore.CYAN + Style.BRIGHT + "=" * 50)
        print(Fore.YELLOW + "Available commands:")
        print(Fore.GREEN + "  /agents  - List all available agents")
        print(Fore.GREEN + "  /evolve  - Evolve agent capabilities")
        print(Fore.GREEN + "  /help    - Show this help message")
        print(Fore.GREEN + "  /quit    - Exit the application")
        print(Fore.YELLOW + "Or just type your query to interact with agents!")
        print(Fore.CYAN + Style.BRIGHT + "=" * 50)

    def process_command(self, cmd: str) -> bool:
        cmd = cmd.strip().lower()
        if cmd == "/agents":
            self._show_agents()
        elif cmd == "/evolve":
            self._toggle_evolution()
        elif cmd == "/help":
            self.display_welcome()
        elif cmd == "/quit":
            print(Fore.RED + "Goodbye!")
            return False
        else:
            print(Fore.RED + f"Unknown command: {cmd}")
        return True

    def run(self) -> None:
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

                result = self.pipeline(user_input)
                self._display_result(result)

            except KeyboardInterrupt:
                print(Fore.RED + "\nInterrupted. Type /quit to exit.")
            except EOFError:
                print(Fore.RED + "\nEOF received. Exiting.")
                break

    def _show_agents(self) -> None:
        print(Fore.GREEN + "Available Agents:")
        if not self.agents:
            print(Fore.WHITE + "  (No agents provided)")
            return
        for agent_name in sorted(self.agents):
            print(Fore.WHITE + f"  - {agent_name}")

    def _toggle_evolution(self) -> None:
        current = self.context.get("evolution_mode", False)
        self.context["evolution_mode"] = not current
        status = "enabled" if self.context["evolution_mode"] else "disabled"
        print(Fore.YELLOW + f"Evolution mode {status}.")

    def _display_result(self, result: Dict[str, Any]) -> None:
        print(Fore.MAGENTA + "\n" + "=" * 40)
        print(Fore.MAGENTA + "INTENT ANALYSIS:")
        intent = result.get("intent", {})
        print(Fore.WHITE + f"  Action: {intent.get('action', 'N/A')}")
        print(Fore.WHITE + f"  Capability: {intent.get('capability', 'N/A')}")
        print(Fore.WHITE + f"  Confidence: {intent.get('confidence', 'N/A')}")

        print(Fore.MAGENTA + "\nAGENT SELECTION:")
        print(Fore.WHITE + f"  Selected Agent: {result.get('agent_name', 'N/A')}")
        print(Fore.WHITE + f"  Version: {result.get('agent_version', 'N/A')}")
        if "routing_reason" in result:
            print(Fore.WHITE + f"  Reasoning: {result.get('routing_reason')}")

        print(Fore.MAGENTA + "\nRESULT:")
        print(Fore.GREEN + result.get("result", "No result"))
        print(Fore.MAGENTA + "=" * 40 + "\n")
