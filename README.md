
# AI Agent Marketplace with Intent Router

A modular prototype demonstrating how a system can route human intent to the correct AI agent using a dynamic agent marketplace with evolution capabilities.

## Overview

This system simulates an agent marketplace where:
1. **User inputs** natural language requests
2. **Intent Parser** converts requests to structured intent using Groq LLM
3. **Router** matches intent to the best available agent
4. **Agent Marketplace** maintains a registry of agents with different capabilities
5. **Evolution Mode** demonstrates how adding better agents improves the system

## Architecture

```
User Request
    → Intent Parser (Groq LLM)
    → Router (Matches intent → capability)
    → Agent Marketplace (Registry of agents)
    → Selected Agent (v1.0 or v2.0 based on mode)
    → Execution Result
```

## Features

- **LLM-Powered Intent Parsing**: Uses Groq to understand user intent
- **Modular Agent Architecture**: Easy to add new agents
- **Two Operating Modes**:
  - **Production Mode**: Uses stable agents (v1.0) - simulates real-world deployment
  - **Evolution Mode**: Uses best available agents (v2.0) - demonstrates marketplace improvement
- **Multiple Agent Types**:
  - Summarization (v1.0 basic, v2.0 advanced with bullet points)
  - Calculator
  - Translator
  - General Assistant

## Prerequisites

- Python 3.8+
- Groq API key (get one at [console.groq.com](https://console.groq.com))

## Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd groq-agent-marketplace
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your-groq-api-key-here
```

## Usage

1. **Start the application**
```bash
python main.py
```

2. **Available commands**
```
/agents  - List all available agents in the marketplace
/evolve  - Toggle evolution mode (shows agent comparisons)
/help    - Show help message
/quit    - Exit the application
```

3. **Example interactions**

**Production Mode (default):**
```
You: Summarize this text about artificial intelligence

System:
- Uses SummarizerAgentV1 (stable version)
- Returns basic summary
```

**Evolution Mode (after typing /evolve):**
```
You: Summarize this text about artificial intelligence

System:
- Shows both available summarizers
- Selects SummarizerAgentV2 (better version)
- Returns enhanced summary with bullet points
- Demonstrates marketplace evolution
```

## Project Structure

```
groq-agent-marketplace/
├── main.py                 # Main orchestrator
├── config/
│   └── settings.py         # Configuration
├── registry/
│   ├── __init__.py
│   └── agent_registry.py   # Agent marketplace registry
├── intent_parser/
│   ├── __init__.py
│   └── parser.py           # NL → structured intent
├── router/
│   ├── __init__.py
│   └── router.py           # Intent → agent routing
├── agents/
│   ├── __init__.py
│   ├── base.py             # Base agent class
│   ├── summarizer.py       # Summarization agents (v1, v2)
│   ├── calculator.py       # Calculator agent
│   ├── translator.py       # Translator agent
│   └── general.py          # General fallback agent
├── executor/
│   ├── __init__.py
│   └── executor.py         # Agent execution
├── cli/
│   ├── __init__.py
│   └── interface.py        # Command-line interface
└── utils/
    └── helpers.py          # Utility functions
```

## How It Works

### 1. Intent Parsing
- User input is sent to Groq LLM
- LLM extracts: action, capability, confidence score
- Falls back to rule-based parsing if LLM fails

### 2. Routing Logic
- Matches intent capability to agent capability
- **Production Mode**: Selects stable version (v1.0)
- **Evolution Mode**: Selects highest version (v2.0 if available)
- Falls back to General Agent if no match found

### 3. Agent Execution
- Selected agent formats prompt using its template
- Calls Groq LLM with appropriate context
- Returns formatted result to user

### 4. Evolution Demonstration
- Multiple agents can have same capability
- Higher versions represent "better" agents
- Toggle `/evolve` to see automatic selection of improved agents
- Demonstrates how marketplace can evolve over time

## Example Session

```
==================================================
        Welcome to Agentic Marketplace
==================================================
Available commands:
  /agents  - List all available agents
  /evolve  - Toggle evolution mode
  /help    - Show this help message
  /quit    - Exit the application

You: /agents

📋 Available Agents:
  • SummarizerAgentV1 v1.0
    Capability: summarization
    Basic text summarization
  
  • SummarizerAgentV2 v2.0
    Capability: summarization
    Advanced summarization with key bullet points
  
  • CalculatorAgent v1.0
    Capability: calculation
    Performs mathematical calculations
  
  • TranslatorAgent v1.0
    Capability: translation
    Translates text to English
  
  • GeneralAgent v1.0
    Capability: general
    General assistant for any query

[PRODUCTION MODE] You: Summarize this: AI is transforming healthcare

📝 Intent: summarize (confidence: 0.95)
🔍 Router: Selected SummarizerAgentV1 v1.0 (stable version)
⚡ Result: [basic summary]

You: /evolve
✅ Evolution mode ENABLED

[EVOLUTION MODE] You: Summarize this: AI is transforming healthcare

📝 Intent: summarize (confidence: 0.95)
🔍 Router: Found 2 agents, selected SummarizerAgentV2 v2.0 (best available)
⚡ Result: [enhanced summary with bullet points]
```

## Adding New Agents

1. Create a new agent class in `agents/` directory
2. Inherit from `BaseAgent`
3. Set name, capability, version, description
4. Define prompt template
5. Implement execute() method
6. Register in `main.py` _register_agents() method

Example:
```python
class MyNewAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="MyAgent",
            capability="my_capability",
            version="1.0",
            description="Does something useful"
        )
        self.prompt_template = "Do this: {input}"
    
    def execute(self, input_text, client, **kwargs):
        prompt = self.prompt_template.format(input=input_text)
        response = client.chat.completions.create(...)
        return response.choices[0].message.content
```

## Configuration

Edit `config/settings.py` to modify:
- `MODEL_NAME`: Groq model to use (default: mixtral-8x7b-32768)
- `MAX_TOKENS`: Maximum response length
- `TEMPERATURE`: LLM temperature setting

## Troubleshooting

**Issue**: "GROQ_API_KEY not found"
**Solution**: Ensure `.env` file exists with valid API key

**Issue**: Summarization always uses GeneralAgent
**Solution**: Check that intent parser outputs capability="summarization" not "text understanding"

**Issue**: Evolution mode not working
**Solution**: Verify router receives evolution_mode flag and implements version-based selection

## Dependencies

- `groq`: Groq API client
- `python-dotenv`: Environment variable management
- `colorama`: Colored console output

## License

MIT

## Acknowledgments

Built as a prototype to demonstrate:
- Dynamic agent selection
- Marketplace evolution concepts
- LLM-powered intent parsing
- Modular agent architecture
```
