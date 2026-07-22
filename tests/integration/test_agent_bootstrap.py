"""Smoke test do ponto de entrada ADK."""

from google.adk.agents import Agent
from google.adk.apps import App

from sinistro_re.agent import root_agent
from sinistro_re.app import app


def test_exports_adk_root_agent_and_app() -> None:
    assert isinstance(root_agent, Agent)
    assert isinstance(app, App)
    assert app.root_agent is root_agent
    assert root_agent.name == "root_agent"
    assert root_agent.tools == []
    assert [agent.name for agent in root_agent.sub_agents] == [
        "investigador_agent",
        "classificador_agent",
        "dossie_agent",
    ]
