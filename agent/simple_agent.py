"""A minimal rule-based agent with built-in tools — no API key required."""

from __future__ import annotations

import ast
import operator
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class AgentResponse:
    """Result returned after the agent handles a user message."""

    message: str
    tool_used: str | None = None


class SimpleAgent:
    """Small agent that routes messages to built-in tools."""

    _SAFE_OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    def run(self, message: str) -> AgentResponse:
        text = message.strip()
        lowered = text.lower()

        if not text:
            return AgentResponse("Please send a message for the agent to handle.")

        if lowered in {"ping", "health", "healthcheck", "status"}:
            return AgentResponse("pong — agent is healthy", tool_used="health")

        if lowered.startswith("time"):
            now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
            return AgentResponse(f"The current UTC time is {now}.", tool_used="time")

        if lowered.startswith("calc ") or lowered.startswith("calculate "):
            expression = text.split(" ", 1)[1].strip()
            try:
                result = self._safe_eval(expression)
            except (ValueError, SyntaxError, TypeError, ZeroDivisionError) as exc:
                return AgentResponse(f"Could not calculate that: {exc}", tool_used="calc")
            return AgentResponse(f"{expression} = {result}", tool_used="calc")

        if lowered.startswith("echo "):
            echoed = text[5:].strip()
            return AgentResponse(echoed or "(empty echo)", tool_used="echo")

        return AgentResponse(
            "I can help with: ping, time, calc <expression>, echo <text>.",
            tool_used=None,
        )

    def _safe_eval(self, expression: str) -> float | int:
        tree = ast.parse(expression, mode="eval")

        def _eval(node: ast.AST) -> float | int:
            if isinstance(node, ast.Expression):
                return _eval(node.body)
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
                return node.value
            if isinstance(node, ast.UnaryOp) and type(node.op) in self._SAFE_OPERATORS:
                return self._SAFE_OPERATORS[type(node.op)](_eval(node.operand))  # type: ignore[operator]
            if isinstance(node, ast.BinOp) and type(node.op) in self._SAFE_OPERATORS:
                return self._SAFE_OPERATORS[type(node.op)](_eval(node.left), _eval(node.right))  # type: ignore[operator]
            raise ValueError("Only basic arithmetic expressions are supported.")

        return _eval(tree)
