# Agentic Marketplace

A comprehensive AI assistant platform featuring a marketplace of specialized agents, intelligent routing, and seamless user interaction.

## Overview

Agentic Marketplace is an advanced AI system that provides a modular, extensible platform for AI agent interactions. It features specialized agents for various tasks, intelligent intent parsing, dynamic agent routing, and a user-friendly command-line interface.

## Features

### Core Components
- **Agent Registry**: Centralized management of AI agents with capability-based organization
- **Intent Parser**: Natural language understanding using Groq's advanced language models
- **Intelligent Router**: Automatic agent selection based on user intent and agent capabilities
- **Agent Executor**: Unified execution engine with structured result handling
- **CLI Interface**: Interactive command-line interface with colored output and command support

### Specialized Agents
- **Summarizer Agents**: Basic and advanced text summarization with bullet points
- **Calculator Agent**: Mathematical computation with precise numeric results
- **Translator Agent**: Multi-language translation with automatic language detection
- **General Agent**: Fallback agent for miscellaneous queries

### Key Capabilities
- Dynamic agent discovery and routing
- Version-based agent prioritization
- Structured result formatting with metadata
- Environment-based configuration management
- Extensible agent architecture with abstract base classes

## Architecture

```
User Input → Intent Parser → Router → Agent Executor → Result
                    ↓
              Agent Registry
                    ↓
               Specialized Agents
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd agentic-marketplace
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your Groq API key
```

## Configuration

Create a `.env` file in the project root with the following variables:

```env
# Required
GROQ_API_KEY=your_groq_api_key_here

# Optional - Model Configuration
MODEL_NAME=llama3-8b-8192
DEFAULT_TEMPERATURE=0.7
DEFAULT_MAX_TOKENS=1000

# Optional - Agent Configuration
AGENT_TIMEOUT=30
MAX_RETRIES=3

# Optional - Logging
LOG_LEVEL=INFO
LOG_FILE=app.log

# Optional - Evolution Demo
ENABLE_EVOLUTION_DEMO=false
```

## Usage

### Running the Application

```bash
python main.py
```

### CLI Commands

- `/agents` - List all available agents
- `/help` - Show help and available commands
- `/quit` - Exit the application
- `/evolve` - Evolution demo (future feature)

### Example Interaction

```
Welcome to Agentic Marketplace
============================================================
You: Summarize this article about AI...

INTENT ANALYSIS:
  Action: summarize
  Capability: summarize
  Confidence: 0.95

AGENT SELECTION:
  Selected Agent: SummarizerAgentV2
  Version: 1.0
  Reasoning: Selected highest version agent from 2 matches

RESULT:
[AI summary with bullet points...]
============================================================
```

## Development

### Adding New Agents

1. Create a new agent class inheriting from `BaseAgent`
2. Implement the `execute()` method
3. Add the agent to the registry in `main.py`
4. Update the `__init__.py` imports

Example:
```python
from agents.base import BaseAgent

class MyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="MyAgent",
            capabilities=["my_capability"],
            version="1.0",
            description="My custom agent",
            prompt_template="Process this: {input}"
        )

    def execute(self, input_text: str, client) -> str:
        # Implementation here
        pass
```

### Project Structure

```
agentic-marketplace/
├── agents/              # Agent implementations
│   ├── base.py         # Abstract base agent
│   ├── summarizer.py   # Summarization agents
│   ├── calculator.py   # Calculator agent
│   └── ...
├── configs/            # Configuration management
├── executers/          # Execution engine
├── intent_parser/      # Intent parsing
├── registry/           # Agent registry
├── routers/            # Agent routing
├── utils/              # Helper utilities
├── main.py             # Application entry point
├── requirements.txt    # Dependencies
└── README.md           # This file
```

## API Reference

### Core Classes

- `AgentRegistry`: Manages agent registration and lookup
- `IntentParser`: Parses user intent from natural language
- `Router`: Routes intents to appropriate agents
- `AgentExecutor`: Executes agents with proper context
- `CLI`: Command-line interface

### Agent Base Class

All agents inherit from `BaseAgent` with these properties:
- `name`: Agent identifier
- `capabilities`: List of supported capabilities
- `version`: Version string for sorting
- `description`: Human-readable description
- `prompt_template`: Template for generating prompts

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Troubleshooting

### Common Issues

- **API Key Error**: Ensure `GROQ_API_KEY` is set in `.env`
- **Import Errors**: Run `pip install -r requirements.txt`
- **Model Not Found**: Check available models in your Groq account

### Getting Help

- Check the logs in `app.log`
- Verify your Groq API key is valid
- Ensure stable internet connection for API calls

## Future Enhancements

- Agent evolution and learning capabilities
- Web-based interface
- Plugin system for third-party agents
- Multi-model support
- Advanced routing algorithms