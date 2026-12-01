"""Agent routing and optional OpenAI-compatible tool calling."""

import json
import logging
import os

import httpx
from fastmcp import Client

from campus_tools import mcp

LOG = logging.getLogger(__name__)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "lookup_campus",
            "description": "Look up campus handbook entries for a student question.",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_campus_topics",
            "description": "List the campus topics the handbook covers.",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
    },
]


async def call_tool(client: Client, name: str, arguments: dict, trace: list) -> dict:
    if name not in {"lookup_campus", "list_campus_topics"}:
        raise ValueError("Unknown campus tool")
    result = await client.call_tool(name, arguments)
    data = result.data
    trace.append({"tool": name, "arguments": arguments, "result": data})
    return data


async def demo_reply(client: Client, messages: list[dict], trace: list) -> str:
    question = messages[-1]["content"]
    normalized = question.lower().strip(" !?.")
    if normalized in {"hi", "hello", "hey", "salam", "help", "topics", "what can you do"}:
        data = await call_tool(client, "list_campus_topics", {}, trace)
        return "I can help with " + ", ".join(data["topics"]) + ". What would you like to know?"
    data = await call_tool(client, "lookup_campus", {"query": question}, trace)
    needs_context = not data["guides"] or normalized in {
        "deadline", "what is the deadline", "what's the deadline", "last date",
        "apply deadline", "and the deadline",
    }
    if needs_context and len(messages) > 1:
        previous = next((item["content"] for item in reversed(messages[:-1]) if item["role"] == "user"), "")
        if previous:
            contextual = await call_tool(client, "lookup_campus", {"query": previous + " " + question}, trace)
            if contextual["guides"]:
                data = contextual
    if not data["guides"]:
        return "I couldn't find that in the UMT Lahore guides. Try a question about library contacts, scholarships, admissions, Wi-Fi, or transcripts."
    return "\n\n".join(
        f'**{guide["title"]}** · {guide["id"]}\n\n{guide["answer"]}\n\n[Official UMT source]({guide["source_url"]}) · Last checked {guide["checked_on"]}'
        for guide in data["guides"]
    )


async def model_reply(client: Client, messages: list[dict], trace: list, api_key: str) -> str:
    conversation = [
        {
            "role": "system",
            "content": "You are Campus Helpdesk for UMT Lahore, an independent student project. Use a campus tool before answering campus questions. Cite guide IDs, official source URLs, and checked_on dates from tool results. Do not invent or infer current hours, deadlines, fees, or account instructions not present in the tools. Say when details are missing. Reply in the student's language when possible. Keep replies concise.",
        },
        *messages,
    ]
    async with httpx.AsyncClient(timeout=10) as http:
        for step in range(3):
            response = await http.post(
                os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/") + "/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json={
                    "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                    "messages": conversation,
                    "tools": TOOLS,
                    "tool_choice": "none" if step == 2 else "auto",
                    "max_tokens": 500,
                },
            )
            response.raise_for_status()
            message = response.json()["choices"][0]["message"]
            calls = message.get("tool_calls") or []
            if not calls:
                answer = message.get("content")
                if not answer:
                    raise ValueError("Model returned an empty answer")
                return answer
            if step == 2 or len(calls) > 3:
                raise ValueError("Tool call limit exceeded")
            conversation.append({
                "role": "assistant",
                "content": message.get("content"),
                "tool_calls": calls,
            })
            for call in calls:
                function = call["function"]
                arguments = json.loads(function["arguments"])
                result = await call_tool(client, function["name"], arguments, trace)
                conversation.append({
                    "role": "tool",
                    "tool_call_id": call["id"],
                    "content": json.dumps(result),
                })
    raise ValueError("Model did not finish")


async def respond(messages: list[dict]) -> dict:
    trace = []
    async with Client(mcp) as client:
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            try:
                answer = await model_reply(client, messages, trace, api_key)
                return {"answer": answer, "mode": "model", "trace": trace}
            except httpx.HTTPStatusError as error:
                response = error.response
                try:
                    provider_code = response.json()["error"]["code"]
                except (ValueError, KeyError, TypeError):
                    provider_code = None
                known_codes = (
                    "invalid_api_key", "insufficient_quota", "rate_limit_exceeded",
                    "model_not_found", "invalid_request_error", "unsupported_country_region_territory",
                )
                LOG.warning(
                    "Model unavailable (HTTP %d, code=%s). Using the handbook.",
                    response.status_code,
                    provider_code if provider_code in known_codes else "unknown",
                )
            except (httpx.HTTPError, ValueError, KeyError, IndexError, TypeError) as error:
                LOG.warning("Model unavailable (%s). Using the handbook.", type(error).__name__)
            trace.clear()
        answer = await demo_reply(client, messages, trace)
        return {"answer": answer, "mode": "demo", "trace": trace}
