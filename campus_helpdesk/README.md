# Campus Helpdesk

[Campus Helpdesk Chatbot (Live on Streamlit)](https://17-abdullah-m-ai-project-submission-campus-helpdeskui-5grsg9.streamlit.app/)

A student support chatbot backed by a fictional campus handbook. Students can ask about library hours, funding, Wi-Fi, transcripts, advising, and careers. Answers show handbook references and the FastMCP calls that produced them.

```text
Browser → Streamlit → FastAPI /chat → Python agent → FastMCP → Campus handbook
                                          ↕
                                  Optional hosted LLM
```

## Run locally

From this directory with Python 3.12:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python launch.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Open http://localhost:8501 for chat or http://127.0.0.1:8000/docs for the API docs. The MCP server also supports standalone stdio with `python campus_tools.py`.

## Demo walkthrough

1. Ask **When does the library close?** The reply should cite **LIB-01**.
2. Expand **FastMCP tool activity** to inspect the actual lookup arguments and result.
3. Ask **How do I apply for financial aid?** The reply should cite **AID-01**.
4. Select **New conversation** to reset the session. Ask about an unsupported topic to see how the handbook handles missing information.

The demo uses keyword routing and real MCP calls without a model credential. For model-driven tool selection and multilingual replies, set `OPENAI_API_KEY` in your environment or Render service settings. Optionally set `OPENAI_MODEL` or `OPENAI_BASE_URL` for an OpenAI-compatible endpoint. Responses identify the mode used. The app falls back to handbook demo mode if the model request fails. Model mode sends recent chat turns to the configured model provider. Chat history lives in the browser session's Streamlit state.

## Streamlit Community Cloud

In Community Cloud, create an app from this GitHub repository and select the
`main` branch and `campus_helpdesk/ui.py` as the entrypoint. Use Python 3.12
in Advanced settings. Community Cloud installs the adjacent `requirements.txt`.

The UI sends requests through the same FastAPI route in process and shows the
same FastMCP activity. The public URL serves the Streamlit UI. To explore the
FastAPI Swagger documentation, use the local launch instructions above.
The handbook demo works with no secrets. To enable model mode, add
`OPENAI_API_KEY` as a top-level Streamlit secret.

## Render

Create a Python Web Service from the repository. Use these commands from its root.

- Build `python -m pip install -r campus_helpdesk/requirements.txt`
- Start `python campus_helpdesk/launch.py`
- Set `PYTHON_VERSION` to `3.12.14`
- Optional HTTP health check `/_stcore/health`

For a standalone ZIP extracted directly as the project, use `python -m pip install -r requirements.txt` and `python launch.py` from the extracted project directory.
