import json
import re
from typing import Optional, Tuple
from colorama import Fore, Style


def format_json_safe(text: str) -> Optional[dict]:
    """Safely parse JSON from LLM output, handling common formatting issues."""
    if not text:
        return None

    # Remove markdown code blocks if present
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    if text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    text = text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # Try to fix common issues
        # Remove trailing commas
        text = re.sub(r',\s*}', '}', text)
        text = re.sub(r',\s*]', ']', text)
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return None


def extract_version_number(version_string: str) -> Tuple[int, ...]:
    """Extract version number tuple for sorting purposes."""
    if not version_string:
        return (0,)

    # Match version patterns like 1.0, 1.0.1, 2.1, etc.
    match = re.match(r'^(\d+)(?:\.(\d+))?(?:\.(\d+))?', version_string)
    if match:
        return tuple(int(part) for part in match.groups() if part is not None)
    else:
        return (0,)


def colored_print(text: str, color: str = "white"):
    """Print text with specified color using colorama."""
    color_map = {
        "black": Fore.BLACK,
        "red": Fore.RED,
        "green": Fore.GREEN,
        "yellow": Fore.YELLOW,
        "blue": Fore.BLUE,
        "magenta": Fore.MAGENTA,
        "cyan": Fore.CYAN,
        "white": Fore.WHITE,
        "reset": Fore.RESET
    }

    color_code = color_map.get(color.lower(), Fore.WHITE)
    print(f"{color_code}{text}{Style.RESET_ALL}")
