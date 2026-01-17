"""LLM Runner - Claude Code CLI wrapper for Python.

A simple, clean interface for running prompts through Claude Code CLI,
with support for structured outputs, file operations, and code generation.

Example:
    ```python
    from llm_runner import LLMRunner

    async def main():
        runner = LLMRunner()

        # Simple prompt
        result = await runner.run("What is the capital of France?")
        print(result.content)

        # Structured output
        from pydantic import BaseModel

        class City(BaseModel):
            name: str
            country: str
            population: int

        city = await runner.run_structured(
            "Give me info about Paris",
            City
        )
        print(f"{city.name} has {city.population} people")

    import asyncio
    asyncio.run(main())
    ```
"""

from .base import (
    LLMProvider,
    LLMResult,
    BaseLLMProvider,
)

from .claude_code import ClaudeCodeProvider

from .runner import (
    LLMRunner,
    quick_prompt,
)

__all__ = [
    # Core classes
    "LLMRunner",
    "LLMResult",

    # Provider
    "ClaudeCodeProvider",
    "LLMProvider",
    "BaseLLMProvider",

    # Convenience
    "quick_prompt",
]

__version__ = "0.1.0"
