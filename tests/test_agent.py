"""Tests for the simple smoke-test agent."""

from agent import SimpleAgent


def test_health_check():
    agent = SimpleAgent()
    response = agent.run("ping")
    assert response.tool_used == "health"
    assert response.message.startswith("pong")


def test_time_tool():
    agent = SimpleAgent()
    response = agent.run("time")
    assert response.tool_used == "time"
    assert "UTC" in response.message


def test_calc_tool():
    agent = SimpleAgent()
    response = agent.run("calc 2 + 3 * 4")
    assert response.tool_used == "calc"
    assert "14" in response.message


def test_echo_tool():
    agent = SimpleAgent()
    response = agent.run("echo hello agent")
    assert response.tool_used == "echo"
    assert response.message == "hello agent"


def test_unknown_message_returns_help():
    agent = SimpleAgent()
    response = agent.run("do something fancy")
    assert response.tool_used is None
    assert "ping" in response.message
