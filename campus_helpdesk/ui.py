"""Streamlit chat interface for Campus Helpdesk."""

import asyncio
import os

import httpx
import streamlit as st

API = os.getenv("CAMPUS_API_URL")
EXAMPLES = (
    "When does the library close?",
    "How do I apply for financial aid?",
    "How do I connect to campus Wi-Fi?",
)
MODE = {"demo": "Handbook demo", "model": "LLM + campus tools"}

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

with st.sidebar:
    st.header("Campus Helpdesk")
    st.caption("A student support demo using a fictional campus handbook.")
    if st.button("New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    show_tools = st.toggle("Show tool activity", value=True)

st.title("Campus Helpdesk")
st.write("Find answers about library hours, financial aid, Wi-Fi, and student services.")
selected = None
if not st.session_state.messages:
    st.caption("Try a question to get started")
    for example in EXAMPLES:
        if st.button(example, key=example):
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
