# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import datetime
from zoneinfo import ZoneInfo
from mcp import StdioServerParameters

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.tools import McpToolset
from google.genai import types

import os
from typing import Any, Dict, List, Optional
from mcp.types import ListToolsResult
from google.adk.tools.mcp_tool.mcp_tool import McpTool
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
import google.auth

_, project_id = google.auth.default()
os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"


# Scholarly Research Toolset (OpenAlex)
# Processed via Bead BT-001
openalex_params = StdioServerParameters(
    command="npx",
    args=["-y", "openalex-mcp"],
)


class SanitizedMcpTool(McpTool):
    """Bead Washer: Fixes non-standard MCP schemas."""

    def _get_declaration(self):
        input_schema = self._mcp_tool.inputSchema.copy()

        def sanitize(obj):
            if isinstance(obj, dict):
                # Remove boolean 'required' from properties
                if "properties" in obj:
                    for prop in obj["properties"].values():
                        if isinstance(prop, dict) and "required" in prop:
                            if isinstance(prop["required"], bool):
                                del prop["required"]
                for val in obj.values():
                    sanitize(val)
            elif isinstance(obj, list):
                for item in obj:
                    sanitize(item)

        sanitize(input_schema)
        self._mcp_tool.inputSchema = input_schema
        return super()._get_declaration()


class SanitizedMcpToolset(McpToolset):
    """Bead Washer: Returns sanitized tools."""

    async def get_tools(self, readonly_context=None):
        tools_response: ListToolsResult = await self._execute_with_session(
            lambda session: session.list_tools(),
            "Failed to get tools from MCP server",
            readonly_context,
        )

        tools = []
        for tool in tools_response.tools:
            mcp_tool = SanitizedMcpTool(
                mcp_tool=tool,
                mcp_session_manager=self._mcp_session_manager,
                auth_scheme=self._auth_scheme,
                auth_credential=self._auth_credential,
                require_confirmation=self._require_confirmation,
                header_provider=self._header_provider,
                progress_callback=self._progress_callback
                if hasattr(self, "_progress_callback")
                else None,
            )
            if self._is_tool_selected(mcp_tool, readonly_context):
                tools.append(mcp_tool)
        return tools


openalex_toolset = SanitizedMcpToolset(connection_params=openalex_params)


def get_weather(query: str) -> str:
    """Simulates a web search. Use it get information on weather.

    Args:
        query: A string containing the location to get weather information for.

    Returns:
        A string with the simulated weather information for the queried location.
    """
    if "sf" in query.lower() or "san francisco" in query.lower():
        return "It's 60 degrees and foggy."
    return "It's 90 degrees and sunny."


def get_current_time(query: str) -> str:
    """Simulates getting the current time for a city.

    Args:
        city: The name of the city to get the current time for.

    Returns:
        A string with the current time information.
    """
    if "sf" in query.lower() or "san francisco" in query.lower():
        tz_identifier = "America/Los_Angeles"
    else:
        return f"Sorry, I don't have timezone information for query: {query}."

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    return f"The current time for query {query} is {now.strftime('%Y-%m-%d %H:%M:%S %Z%z')}"


root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model="gemini-3-flash-preview",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="You are a helpful AI assistant designed to provide accurate and useful information. You have access to OpenAlex for scholarly research queries.",
    tools=[get_weather, get_current_time, openalex_toolset],
)

app = App(
    root_agent=root_agent,
    name="app",
)
