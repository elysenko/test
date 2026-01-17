"""Base LLM provider abstraction."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, TypeVar, Type, List, Dict, Any
import json

from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


class LLMProvider(Enum):
    """Supported LLM providers."""
    CLAUDE_CODE = "claude-code"


@dataclass
class LLMResult:
    """Result from an LLM call."""
    content: str
    model: Optional[str] = None
    provider: Optional[LLMProvider] = None
    usage: dict = field(default_factory=dict)
    raw_response: Optional[dict] = None
    tool_calls: list = field(default_factory=list)
    files_written: list = field(default_factory=list)

    @classmethod
    def from_json(cls, json_str: str) -> "LLMResult":
        """Parse LLMResult from JSON string."""
        data = json.loads(json_str)
        return cls(
            content=data.get("result", data.get("content", "")),
            model=data.get("model"),
            usage=data.get("usage", {}),
            raw_response=data
        )

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            "content": self.content,
            "model": self.model,
            "provider": self.provider.value if self.provider else None,
            "usage": self.usage,
            "tool_calls": self.tool_calls,
            "files_written": self.files_written
        }


def _clean_json_keys(obj: Any) -> Any:
    """Recursively clean JSON object keys by stripping embedded quote characters."""
    if isinstance(obj, dict):
        return {
            k.strip('"\'').strip(): _clean_json_keys(v)
            for k, v in obj.items()
        }
    elif isinstance(obj, list):
        return [_clean_json_keys(item) for item in obj]
    return obj


def _extract_json(text: str) -> Optional[Dict[str, Any]]:
    """Extract JSON from text, handling markdown code blocks."""
    # Try direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Try extracting from markdown code blocks
    import re
    patterns = [
        r'```json\s*([\s\S]*?)\s*```',
        r'```\s*([\s\S]*?)\s*```',
        r'\{[\s\S]*\}',
        r'\[[\s\S]*\]'
    ]

    for pattern in patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            try:
                return json.loads(match)
            except json.JSONDecodeError:
                continue

    return None


class BaseLLMProvider(ABC):
    """Base class for LLM providers."""

    @property
    @abstractmethod
    def provider_type(self) -> LLMProvider:
        """Return the provider type enum."""
        pass

    @abstractmethod
    async def run(self, prompt: str, model: Optional[str] = None) -> LLMResult:
        """Execute prompt and return result."""
        pass

    @abstractmethod
    def get_available_models(self) -> list[str]:
        """Return list of available models for this provider."""
        pass

    @abstractmethod
    def get_default_model(self) -> str:
        """Return the default model for this provider."""
        pass

    async def run_structured(
        self,
        prompt: str,
        response_model: Type[T],
        model: Optional[str] = None
    ) -> T:
        """Execute prompt and return structured response.

        Args:
            prompt: The prompt to send to the LLM
            response_model: Pydantic model class for the response
            model: Optional model override

        Returns:
            Instance of response_model with validated data
        """
        # Enhance prompt to request JSON
        json_prompt = f"""{prompt}

IMPORTANT: Respond with valid JSON only. No markdown, no explanation.
The response must match this schema:
{response_model.model_json_schema()}"""

        result = await self.run(json_prompt, model)

        data = _extract_json(result.content)
        if data is None:
            raise ValueError(f"Failed to parse JSON from response: {result.content[:200]}")

        data = _clean_json_keys(data)

        # Handle array responses - take first item if model expects single object
        if isinstance(data, list) and len(data) > 0:
            data = data[0]

        return response_model.model_validate(data)

    async def run_structured_list(
        self,
        prompt: str,
        response_model: Type[T],
        model: Optional[str] = None
    ) -> List[T]:
        """Execute prompt and return list of structured responses."""
        json_prompt = f"""{prompt}

IMPORTANT: Respond with a JSON array only. No markdown, no explanation.
Each item must match this schema:
{response_model.model_json_schema()}"""

        result = await self.run(json_prompt, model)

        data = _extract_json(result.content)
        if data is None:
            return []

        data = _clean_json_keys(data)

        if isinstance(data, dict):
            data = [data]

        return [response_model.model_validate(item) for item in data]
