"""Composição da aplicação ADK."""

from google.adk.apps import App

from sinistro_re.agent import root_agent
from sinistro_re.config.settings import get_settings

app = App(name=get_settings().app_name, root_agent=root_agent)

