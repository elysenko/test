"""Claude Code CLI provider - uses Claude Max subscription."""

import asyncio
import json
import shutil
from typing import Optional, List, Dict, Any

from .base import BaseLLMProvider, LLMProvider, LLMResult


class ClaudeCodeProvider(BaseLLMProvider):
    """Provider using Claude Code CLI (leverages Claude Max subscription).

    This provider wraps the `claude` CLI tool to execute prompts.
    It requires Claude Code to be installed and authenticated.

    Models:
        - sonnet: Claude Sonnet (faster, cheaper)
        - opus: Claude Opus (more capable)
        - haiku: Claude Haiku (fastest, cheapest)
    """

    AVAILABLE_MODELS = ["sonnet", "opus", "haiku"]
    DEFAULT_MODEL = "sonnet"

    def __init__(self, model: Optional[str] = None):
        """Initialize Claude Code provider.

        Args:
            model: Default model to use (sonnet, opus, or haiku)
        """
        self._default_model = model or self.DEFAULT_MODEL
        self._verify_cli()

    def _verify_cli(self):
        """Verify Claude Code CLI is available."""
        if not shutil.which("claude"):
            raise RuntimeError(
                "Claude Code CLI not found. Install with: npm install -g @anthropic-ai/claude-code"
            )

    @property
    def provider_type(self) -> LLMProvider:
        return LLMProvider.CLAUDE_CODE

    async def run(self, prompt: str, model: Optional[str] = None) -> LLMResult:
        """Execute prompt via Claude Code CLI.

        Args:
            prompt: The prompt to send
            model: Model to use (sonnet, opus, haiku)

        Returns:
            LLMResult with the response
        """
        model = model or self._default_model

        cmd = [
            "claude",
            "-p", prompt,
            "--output-format", "json",
            "--model", model
        ]

        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await proc.communicate()

        if proc.returncode != 0:
            error_msg = stderr.decode() if stderr else "Unknown error"
            raise RuntimeError(f"Claude Code CLI failed: {error_msg}")

        try:
            data = json.loads(stdout.decode())
            return LLMResult(
                content=data.get("result", ""),
                model=model,
                provider=self.provider_type,
                usage=data.get("usage", {}),
                raw_response=data
            )
        except json.JSONDecodeError:
            # If JSON parsing fails, return raw output as content
            return LLMResult(
                content=stdout.decode(),
                model=model,
                provider=self.provider_type
            )

    def get_available_models(self) -> list[str]:
        """Return available Claude models."""
        return self.AVAILABLE_MODELS.copy()

    def get_default_model(self) -> str:
        """Return the default model."""
        return self._default_model

    async def run_with_project(
        self,
        prompt: str,
        project_dir: str,
        model: Optional[str] = None,
        allow_file_write: bool = True,
        allowed_tools: Optional[List[str]] = None,
        max_turns: Optional[int] = None
    ) -> LLMResult:
        """Run Claude Code with project directory access.

        This method allows Claude to read/write files in the project directory,
        making it suitable for code generation tasks.

        Args:
            prompt: The prompt to send
            project_dir: Directory for file operations
            model: Model to use (sonnet, opus, haiku)
            allow_file_write: Whether to allow file writes (requires --dangerously-skip-permissions)
            allowed_tools: List of allowed tool names (Read, Write, Edit, Bash, Glob, Grep, etc.)
            max_turns: Maximum number of agentic turns

        Returns:
            LLMResult with files_written populated
        """
        model = model or self._default_model

        cmd = [
            "claude",
            "-p", prompt,
            "--output-format", "json",
            "--model", model,
        ]

        # Add project directory
        cmd.extend(["--cwd", project_dir])

        if allow_file_write:
            cmd.append("--dangerously-skip-permissions")

        if allowed_tools:
            cmd.extend(["--allowedTools", ",".join(allowed_tools)])

        if max_turns:
            cmd.extend(["--max-turns", str(max_turns)])

        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=project_dir
        )
        stdout, stderr = await proc.communicate()

        if proc.returncode != 0:
            error_msg = stderr.decode() if stderr else "Unknown error"
            raise RuntimeError(f"Claude Code CLI failed: {error_msg}")

        try:
            data = json.loads(stdout.decode())
            tool_calls = self._extract_tool_calls(data)
            files_written = self._extract_written_files(tool_calls)

            return LLMResult(
                content=data.get("result", ""),
                model=model,
                provider=self.provider_type,
                usage=data.get("usage", {}),
                raw_response=data,
                tool_calls=tool_calls,
                files_written=files_written
            )
        except json.JSONDecodeError:
            return LLMResult(
                content=stdout.decode(),
                model=model,
                provider=self.provider_type
            )

    async def run_conversation(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None
    ) -> LLMResult:
        """Run a multi-turn conversation.

        Args:
            messages: List of {"role": "user"|"assistant", "content": "..."}
            model: Model to use

        Returns:
            LLMResult with the response
        """
        # Build conversation prompt
        prompt_parts = []
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if role == "user":
                prompt_parts.append(f"User: {content}")
            else:
                prompt_parts.append(f"Assistant: {content}")

        # Add final user turn marker if last message was from assistant
        if messages and messages[-1].get("role") == "assistant":
            prompt_parts.append("User: ")

        prompt = "\n\n".join(prompt_parts)
        return await self.run(prompt, model)

    def _extract_tool_calls(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract tool calls from Claude Code JSON response."""
        tool_calls = []

        messages = data.get("messages", [])
        for message in messages:
            if message.get("role") == "assistant":
                content = message.get("content", [])
                if isinstance(content, list):
                    for block in content:
                        if block.get("type") == "tool_use":
                            tool_calls.append({
                                "tool": block.get("name"),
                                "input": block.get("input", {}),
                                "id": block.get("id")
                            })

        return tool_calls

    def _extract_written_files(self, tool_calls: List[Dict[str, Any]]) -> List[str]:
        """Extract file paths from Write/Edit tool calls."""
        files = []
        for call in tool_calls or []:
            tool_name = call.get("tool", "")
            if tool_name in ("Write", "Edit"):
                path = call.get("input", {}).get("file_path")
                if path and path not in files:
                    files.append(path)
        return files
