# UMT Lahore Campus Helpdesk

[Open the live chatbot](https://17-abdullah-m-ai-project-submission-campus-helpdeskui-5grsg9.streamlit.app/)

An independent student project that helps UMT Lahore students and applicants find official information about admissions, scholarships, library contacts, and student services. Lookup replies show the UMT source and the date it was checked. The interface uses the [UMT logo from the university website](https://www.umt.edu.pk/images/umt-logo.png).

**How it works** — Streamlit sends the question to FastAPI `/chat`. The Python agent selects a FastMCP tool and formats what it returns. The live **UMT source lookup** mode uses rules and curated UMT sources. Optional OpenAI mode requires a working `OPENAI_API_KEY` in Streamlit Secrets.

## Try the demo

1. Ask **How do I apply for BS Computer Science?** Open the official eligibility page or application portal from the reply.
2. Ask **What scholarships does UMT offer?** Open the UMT scholarship calculator.
3. Expand **FastMCP tool activity** to see the `lookup_campus` arguments and result.

## Screenshots

![UMT Campus Helpdesk home screen and starter questions](screenshots/home.png)

![Library reply with an official UMT source, last-checked date, and FastMCP tool activity](screenshots/library-lookup.png)

## Run locally

From `campus_helpdesk` with Python 3.12 or 3.14:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python launch.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Open [the chat](http://localhost:8501) or [FastAPI Swagger docs](http://127.0.0.1:8000/docs). On Streamlit Community Cloud, deploy `campus_helpdesk/ui.py` from `main`.

## Source updates and testing

Review official links before each admissions intake. Update the affected summary and `checked_on` date in `campus_tools.py`, then retest the reply and its links. For unverified deadlines, the chatbot directs students to UMT Admissions.

### Student pilot

Student testing is pending. Ask three to five students to find the BS Computer Science eligibility page, confirm where to check the current deadline, and locate the scholarship calculator. Use anonymous participant IDs.

| Participant ID | Task | Completed unaided? | What was unclear? |
|---|---|---|---|
| | | | |
