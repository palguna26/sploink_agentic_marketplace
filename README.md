# Intent Parser

A Python class for parsing user intents using Groq's language models.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```python
from groq import Groq
from intent_parser import IntentParser

# Initialize Groq client
client = Groq(api_key="your-groq-api-key")

# Create IntentParser instance
parser = IntentParser(client)

# Parse user input
intent = parser.parse("I want to book a flight to Paris")

print(f"Action: {intent.action}")
print(f"Capability: {intent.capability}")
print(f"Confidence: {intent.confidence}")
print(f"Original Text: {intent.original_text}")
```

## Intent Object

The `parse` method returns an `Intent` object with the following attributes:

- `action`: The main action the user wants to perform (string)
- `capability`: The capability or feature involved (string)
- `confidence`: Confidence score between 0 and 1 (float)
- `original_text`: The original user input (string)

## Error Handling

The parser handles errors gracefully:

- If the Groq API call fails, it returns an Intent with `action='error'`, `capability='error'`, `confidence=0.0`
- If JSON parsing fails, it returns an Intent with `action='unknown'`, `capability='unknown'`, `confidence=0.0`

## Troubleshooting

- Ensure you have a valid Groq API key
- Check your internet connection for API calls
- Verify the model name is available in your Groq account