"""Streamlit chat interface for Campus Helpdesk."""

import asyncio
import os
from pathlib import Path

import httpx
import streamlit as st

API = os.getenv("CAMPUS_API_URL")
EXAMPLES = (
    "When does the library close?",
    "What scholarships does UMT offer?",
    "How do I apply for BS Computer Science?",
)
MODE = {"demo": "UMT source lookup", "model": "LLM + campus tools"}

async def request_chat(messages):
    if API:
        async with httpx.AsyncClient(base_url=API, timeout=40) as client:
            response = await client.post("/chat", json={"messages": messages})
    else:
        from api import app

        # Community Cloud starts only the Streamlit script. Route through the
        # same FastAPI app in process without opening a second port.
        async with asyncio.timeout(40):
            async with httpx.AsyncClient(
                transport=httpx.ASGITransport(app=app),
                base_url="http://campus-helpdesk.internal",
            ) as client:
                response = await client.post("/chat", json={"messages": messages})
    response.raise_for_status()
    return response.json()


st.set_page_config(page_title="Campus Helpdesk", page_icon="🎓")
st.session_state.setdefault("messages", [])
stylesheet = Path(__file__).with_name("interface.css").read_text(encoding="utf-8")
st.html(f"<style>{stylesheet}</style>")

with st.sidebar:
    st.header("Conversation")
    st.caption("Independent student project using public UMT sources.")
    if st.button("New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    show_tools = st.toggle("Show tool activity", value=True)

st.html("""
<header class="campus-hero">
    <h1>Campus Helpdesk</h1>
    <p>Find library contacts, scholarships, admissions guidance, and student services for UMT Lahore.</p>
</header>
""")
selected = None
if not st.session_state.messages:
    with st.container(key="starter_questions"):
        st.subheader("Try a question")
        for column, example in zip(st.columns(len(EXAMPLES)), EXAMPLES):
            if column.button(example, key=example, width="stretch"):
                selected = example


def display_message(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "mode" in message:
            st.caption(MODE[message["mode"]])
        if show_tools and message.get("trace"):
            with st.expander("FastMCP tool activity"):
                for event in message["trace"]:
                    st.code(event["tool"], language=None)
                    st.json({"arguments": event["arguments"], "result": event["result"]}, expanded=False)


for message in st.session_state.messages:
    display_message(message)
question = (st.chat_input("Ask about campus services", max_chars=2000) or selected or "").strip()
if question:
    user_message = {"role": "user", "content": question}
    display_message(user_message)
    history = [
        {"role": message["role"], "content": message["content"][:4000]}
        for message in st.session_state.messages[-12:]
    ]
    try:
        with st.spinner("Checking campus resources…"):
            result = asyncio.run(request_chat([*history, user_message]))
    except (httpx.HTTPError, TimeoutError, ValueError):
        st.error("The helpdesk did not respond. Please try your question again in a moment.")
    else:
        reply = {"role": "assistant", "content": result["answer"], "mode": result["mode"], "trace": result["trace"]}
        st.session_state.messages.extend((user_message, reply))
        st.rerun()
