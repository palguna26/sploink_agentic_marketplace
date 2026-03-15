# Architecture Documentation

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE (CLI)                          │
│                           cli/interface.py                           │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         MAIN ORCHESTRATOR                            │
│                              main.py                                  │
│                    (Dependency Injection & Flow)                      │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                          INTENT PARSER                                │
│                        intent_parser/parser.py                        │
│                                                                       │
│              ┌─────────────────────────────────────┐                 │
│              │  LLM-based Parsing (Groq)           │                 │
│              │  Rule-based Fallback                 │                 │
│              │  Confidence Scoring                   │                 │
│              └─────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                             ROUTER                                    │
│                           router/router.py                            │
│                                                                       │
│              ┌─────────────────────────────────────┐                 │
│              │  Capability Matching                │                 │
│              │  Alias Resolution                    │                 │
│              │  Version Comparison                   │                 │
│              │  Evolution Mode Logic                 │                 │
│              └─────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                        AGENT MARKETPLACE                              │
│                        registry/agent_registry.py                     │
│                                                                       │
│              ┌─────────────────────────────────────┐                 │
│              │  Agent Registration                  │                 │
│              │  Capability-based Indexing           │                 │
│              │  Version Management                   │                 │
│              │  Agent Discovery                      │                 │
│              └─────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                           AGENT LAYER                                 │
│                            agents/                                    │
│                                                                       │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐│
│  │   BaseAgent  │ │SummarizerV1  │ │SummarizerV2  │ │ Calculator   ││
│  │   (Abstract) │ │   (v1.0)     │ │   (v2.0)     │ │   (v1.0)     ││
│  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘│
│                                                                       │
│  ┌──────────────┐ ┌──────────────┐                                   │
│  │  Translator  │ │   General    │                                   │
│  │   (v1.0)     │ │   (v1.0)     │                                   │
│  └──────────────┘ └──────────────┘                                   │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                          AGENT EXECUTOR                               │
│                         executor/executor.py                          │
│                                                                       │
│              ┌─────────────────────────────────────┐                 │
│              │  Prompt Formatting                   │                 │
│              │  Groq API Integration                 │                 │
│              │  Response Processing                   │                 │
│              └─────────────────────────────────────┘                 │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                           GROQ LLM                                    │
│                     (mixtral-8x7b-32768)                              │
└─────────────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Configuration Layer (`config/`)
```python
settings.py
├── MODEL_NAME = "mixtral-8x7b-32768"
├── MAX_TOKENS = 500
├── TEMPERATURE = 0.7
└── Environment variables (GROQ_API_KEY)
```

### 2. Intent Parser (`intent_parser/parser.py`)
**Purpose**: Convert natural language to structured intent

**Flow**:
1. Receive raw user input
2. Call Groq with parsing prompt
3. Extract JSON: `{action, capability, confidence}`
4. Fallback to rule-based if LLM fails
5. Return structured intent object

**Example**:
```
Input: "Summarize this article about AI"
Output: {
    "action": "summarize",
    "capability": "summarization",
    "confidence": 0.95,
    "original_text": "Summarize this article about AI"
}
```

### 3. Agent Registry (`registry/agent_registry.py`)
**Purpose**: Marketplace that stores and manages agents

**Data Structure**:
```python
{
    "SummarizerAgentV1": Agent(
        name="SummarizerAgentV1",
        capability="summarization",
        version="1.0",
        description="Basic text summarization",
        prompt_template="Summarize: {input}"
    ),
    "SummarizerAgentV2": Agent(
        name="SummarizerAgentV2", 
        capability="summarization",
        version="2.0",
        description="Advanced summarization with bullet points",
        prompt_template="Summarize with key points: {input}"
    ),
    # ... other agents
}
```

**Key Methods**:
- `register_agent(agent)`: Add agent to marketplace
- `get_agents_by_capability(capability)`: Find agents by capability
- `get_agents_by_version(capability, version)`: Filter by version
- `list_all_agents()`: Get all agent metadata

### 4. Router (`router/router.py`)
**Purpose**: Match intents to the best available agent

**Routing Logic**:
```python
def route(intent, evolution_mode=False):
    # 1. Extract required capability
    capability = intent["capability"]
    
    # 2. Find all agents with that capability
    agents = registry.get_agents_by_capability(capability)
    
    # 3. If none found, try alias matching
    if not agents:
        agents = match_by_alias(capability)
    
    # 4. Select agent based on mode
    if evolution_mode:
        # Evolution Mode: Choose highest version
        return max(agents, key=lambda a: a.version)
    else:
        # Production Mode: Choose stable version (v1.0)
        return first_v1_agent(agents) or agents[0]
```

**Alias Mapping**:
```python
CAPABILITY_ALIASES = {
    "summarization": ["summarize", "summary", "tl;dr", "sum up"],
    "calculation": ["calculate", "compute", "math", "+", "-", "*", "/"],
    "translation": ["translate", "translation", "convert language"],
    "general": ["ask", "question", "what", "who", "where", "when", "why"]
}
```

### 5. Agent Layer (`agents/`)
**Base Agent Abstract Class**:
```python
class BaseAgent(ABC):
    name: str
    capability: str
    version: str
    description: str
    prompt_template: str
    
    @abstractmethod
    def execute(input_text, client, **kwargs):
        """Execute agent-specific logic"""
        pass
    
    def get_metadata():
        """Return agent info for registry"""
        return {...}
```

**Concrete Agents**:

| Agent | Capability | Version | Description |
|-------|------------|---------|-------------|
| SummarizerAgentV1 | summarization | 1.0 | Basic text summarization |
| SummarizerAgentV2 | summarization | 2.0 | Advanced with bullet points |
| CalculatorAgent | calculation | 1.0 | Mathematical calculations |
| TranslatorAgent | translation | 1.0 | Language translation |
| GeneralAgent | general | 1.0 | Fallback for any query |

### 6. Agent Executor (`executor/executor.py`)
**Purpose**: Execute selected agent with Groq

**Process**:
1. Format prompt using agent's template
2. Add intent context for better results
3. Call Groq API with parameters
4. Return formatted response

**Example**:
```python
def execute(agent, user_input, intent):
    # Enhance prompt with intent context
    prompt = f"""
    Context: User wants to {intent['action']} 
    (confidence: {intent['confidence']})
    
    Task: {agent.prompt_template.format(input=user_input)}
    """
    
    # Call Groq
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS
    )
    
    return response.choices[0].message.content
```

### 7. CLI Interface (`cli/interface.py`)
**Purpose**: User interaction layer

**Features**:
- Color-coded output using colorama
- Command processing (/agents, /evolve, /help, /quit)
- Mode indicator (PRODUCTION/EVOLUTION)
- Step-by-step pipeline visualization

**Commands**:
- `/agents` - List all marketplace agents
- `/evolve` - Toggle evolution mode
- `/help` - Show help
- `/quit` - Exit

### 8. Main Orchestrator (`main.py`)
**Purpose**: Dependency injection and flow control

**Initialization**:
```python
1. Load environment variables
2. Initialize Groq client
3. Create AgentRegistry
4. Register all agents
5. Initialize IntentParser (with Groq)
6. Initialize Router (with registry)
7. Initialize Executor (with Groq)
8. Start CLI
```

**Processing Pipeline**:
```python
def process(user_input):
    # Step 1: Parse intent
    intent = intent_parser.parse(user_input)
    
    # Step 2: Route to agent
    agent = router.route(intent, evolution_mode)
    
    # Step 3: Execute
    result = executor.execute(agent, user_input, intent)
    
    return {
        "intent": intent,
        "agent": agent.get_metadata(),
        "result": result,
        "evolution_mode": evolution_mode
    }
```

### 9. Utilities (`utils/helpers.py`)
Helper functions for:
- JSON parsing with error handling
- Version number extraction
- Text formatting
- Logging utilities

## Data Flow

### Production Mode (evolution_mode = False)
```
User: "Summarize this text"
    ↓
Intent Parser: {action: "summarize", capability: "summarization", confidence: 0.95}
    ↓
Router: Finds summarization agents [V1, V2]
    ↓
Router: Selects V1 (stable version)
    ↓
Executor: Calls Groq with V1's prompt
    ↓
Output: Basic summary
```

### Evolution Mode (evolution_mode = True)
```
User: "Summarize this text" 
    ↓
Intent Parser: {action: "summarize", capability: "summarization", confidence: 0.95}
    ↓
Router: Finds summarization agents [V1, V2]
    ↓
Router: Shows comparison, selects V2 (higher version)
    ↓
Executor: Calls Groq with V2's enhanced prompt
    ↓
Output: Advanced summary with bullet points
    ↓
UI: Shows evolution message: "Marketplace evolved to use better agent"
```

## Key Design Decisions

1. **Modular Architecture**: Each component has single responsibility
2. **Dependency Injection**: Components receive dependencies via constructors
3. **LLM-First**: Groq used for both parsing AND execution
4. **Evolution Demonstration**: Toggleable mode shows marketplace improvement
5. **Fallback Mechanisms**: Rule-based parsing if LLM fails
6. **Type Hints**: Clear interfaces between components

## Technology Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.8+ |
| LLM Provider | Groq (mixtral-8x7b-32768) |
| API Client | groq Python package |
| Config Management | python-dotenv |
| CLI Formatting | colorama |
| Architecture | Modular with dependency injection |

This architecture provides a clean, extensible foundation for an AI agent marketplace that can evolve over time.