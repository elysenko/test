"""LLM Runner - Simple interface for Claude Code CLI."""

from typing import Optional, Type, TypeVar, List

from pydantic import BaseModel

from .base import LLMResult
from .claude_code import ClaudeCodeProvider

T = TypeVar("T", bound=BaseModel)


class LLMRunner:
    """Simple LLM runner using Claude Code CLI.

    This class provides a clean interface for running prompts through
    Claude Code CLI, with support for structured outputs and file operations.

    Example:
        ```python
        from llm_runner import LLMRunner

        runner = LLMRunner()

        # Simple prompt
        result = await runner.run("What is 2+2?")
        print(result.content)

        # Structured output
        from pydantic import BaseModel

        class Answer(BaseModel):
            value: int
            explanation: str

        answer = await runner.run_structured(
            "What is 2+2? Explain.",
            Answer
        )
        print(answer.value, answer.explanation)

        # Code generation with file access
        result = await runner.run_code_generation(
            "Create a hello world Python script",
            project_dir="/path/to/project"
        )
        print(result.files_written)
        ```
    """

    def __init__(self, default_model: str = "sonnet"):
        """Initialize LLM runner.

        Args:
            default_model: Default model to use (sonnet, opus, haiku)
        """
        self.provider = ClaudeCodeProvider(model=default_model)
        self.default_model = default_model

    async def run(
        self,
        prompt: str,
        model: Optional[str] = None
    ) -> LLMResult:
        """Execute a prompt and return the result.

        Args:
            prompt: The prompt to send to Claude
            model: Optional model override (sonnet, opus, haiku)

        Returns:
            LLMResult with the response content
        """
        return await self.provider.run(prompt, model or self.default_model)

    async def run_structured(
        self,
        prompt: str,
        response_model: Type[T],
        model: Optional[str] = None
    ) -> T:
        """Execute prompt and return structured response.

        The LLM will be instructed to return JSON matching the Pydantic model schema.

        Args:
            prompt: The prompt to send
            response_model: Pydantic model class for the response
            model: Optional model override

        Returns:
            Instance of response_model with validated data

        Example:
            ```python
            class Person(BaseModel):
                name: str
                age: int

            person = await runner.run_structured(
                "Generate a random person",
                Person
            )
            ```
        """
        return await self.provider.run_structured(
            prompt, response_model, model or self.default_model
        )

    async def run_structured_list(
        self,
        prompt: str,
        response_model: Type[T],
        model: Optional[str] = None
    ) -> List[T]:
        """Execute prompt and return list of structured responses.

        Args:
            prompt: The prompt to send
            response_model: Pydantic model class for each item
            model: Optional model override

        Returns:
            List of response_model instances
        """
        return await self.provider.run_structured_list(
            prompt, response_model, model or self.default_model
        )

    async def run_code_generation(
        self,
        prompt: str,
        project_dir: str,
        model: str = "sonnet",
        allowed_tools: Optional[List[str]] = None,
        max_turns: Optional[int] = None
    ) -> LLMResult:
        """Run code generation with file system access.

        This method allows Claude to read, write, and edit files in the
        specified project directory. Use with caution.

        Args:
            prompt: The code generation prompt
            project_dir: Directory for file operations
            model: Model to use (sonnet recommended for code)
            allowed_tools: Tools to allow (defaults to file and bash tools)
            max_turns: Maximum agentic turns

        Returns:
            LLMResult with files_written list populated
        """
        if allowed_tools is None:
            allowed_tools = ["Read", "Write", "Edit", "Bash", "Glob", "Grep"]

        return await self.provider.run_with_project(
            prompt=prompt,
            project_dir=project_dir,
            model=model,
            allow_file_write=True,
            allowed_tools=allowed_tools,
            max_turns=max_turns
        )

    async def run_with_context(
        self,
        prompt: str,
        context_files: List[str],
        model: Optional[str] = None
    ) -> LLMResult:
        """Run a prompt with file context.

        Reads the specified files and includes their content in the prompt.

        Args:
            prompt: The prompt to send
            context_files: List of file paths to include as context
            model: Optional model override

        Returns:
            LLMResult with the response
        """
        context_parts = []
        for file_path in context_files:
            try:
                with open(file_path, 'r') as f:
                    content = f.read()
                context_parts.append(f"### File: {file_path}\n```\n{content}\n```")
            except Exception as e:
                context_parts.append(f"### File: {file_path}\n(Error reading: {e})")

        full_prompt = f"""Context files:

{chr(10).join(context_parts)}

---

{prompt}"""

        return await self.run(full_prompt, model)

    def get_available_models(self) -> List[str]:
        """Return list of available models."""
        return self.provider.get_available_models()


# Convenience function for quick one-off prompts
async def quick_prompt(prompt: str, model: str = "sonnet") -> str:
    """Run a quick prompt and return just the content.

    Args:
        prompt: The prompt to send
        model: Model to use (sonnet, opus, haiku)

    Returns:
        The response content as a string
    """
    runner = LLMRunner(default_model=model)
    result = await runner.run(prompt)
    return result.content
