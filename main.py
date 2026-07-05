#!/usr/bin/env python3
"""CLI entry point for the simple smoke-test agent."""

from __future__ import annotations

import argparse
import sys

from agent import SimpleAgent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the simple smoke-test agent.")
    parser.add_argument(
        "message",
        nargs="?",
        default="ping",
        help='Message for the agent (default: "ping")',
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Run a quick health check and exit with status 0 on success.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    agent = SimpleAgent()

    if args.check:
        response = agent.run("ping")
        ok = response.message.startswith("pong")
        print(response.message)
        return 0 if ok else 1

    response = agent.run(args.message)
    if response.tool_used:
        print(f"[{response.tool_used}] {response.message}")
    else:
        print(response.message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
