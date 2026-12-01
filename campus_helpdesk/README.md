# Campus Helpdesk

[Campus Helpdesk Chatbot (Live on Streamlit)](https://17-abdullah-m-ai-project-submission-campus-helpdeskui-5grsg9.streamlit.app/)

A student support chatbot using public, official University of Management and Technology (UMT) Lahore sources. It covers library contacts, scholarships, admissions, IT, records, counselling, and campus contacts. Lookup replies include official UMT links and the FastMCP calls that produced them. This is an independent student project. The summaries are curated and do not scrape UMT pages at runtime.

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

1. Ask **When does the library close?** The reply should cite **LIB-01** and point to the official LRC contact page for current hours.
2. Expand **FastMCP tool activity** to inspect the actual lookup arguments and result.
3. Ask **What scholarships does UMT offer?** The reply should cite **AID-01**.
4. Select **New conversation** to reset the session. Ask about an unsupported topic to see how the handbook handles missing information.

The demo uses keyword routing over official UMT reference summaries and real MCP calls without a model credential. For model-driven tool selection and multilingual replies, set `OPENAI_API_KEY` in your environment or Render service settings. Optionally set `OPENAI_MODEL` or `OPENAI_BASE_URL` for an OpenAI-compatible endpoint. Responses identify the mode used. The app falls back to handbook demo mode if the model request fails. Model mode sends recent chat turns to the configured model provider. Chat history lives in the browser session's Streamlit state.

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

## Keep the UMT information current

Before each admissions intake, review the official links in `campus_tools.py`.
Update the affected summary and its `checked_on` date after verifying the page.
Use the admissions contact when the current intake deadline or fee is unclear.
After each update, ask the affected questions in the live app and open their
source links. The date shown in a reply is the source review date.

## Student pilot

Ask three to five UMT students or applicants to use the live app. Ask them to
think aloud and try one question of their own after these tasks.

| Task | What counts as success |
|---|---|
| Find out how to apply for BS Computer Science | Student opens the official eligibility page and reaches the application portal |
| Find the current intake deadline | Student finds the admissions contact to confirm the date |
| Check scholarship options | Student opens the scholarship page or reaches the official calculator |

Record one row per task. Use participant IDs such as P01 and leave personal
details out of the notes.

| Participant ID | Task or question | Completed unaided? | Where they got stuck or what was missing |
|---|---|---|---|
| | | | |

Review failures, update the relevant guide or interface, and repeat the affected
task. This table is a template for collecting results during the pilot.
