Project Title: AI Email Assistant, Automated Outreach System & Client Portal SaaS

[Campus Helpdesk Chatbot (Live on Streamlit)](https://17-abdullah-m-ai-project-submission-campus-helpdeskui-5grsg9.streamlit.app/) · [Setup and demo guide](campus_helpdesk/README.md)

Ask about BS Computer Science admissions or scholarships and see official UMT Lahore sources and FastMCP tool activity.

Overview:
This submission brings together three complementary solutions: a modular Python AI email assistant, an n8n-powered outreach automation workflow, and a client portal SaaS web application. Together, they cover context-aware email creation, automated outreach, and a web-based client portal experience.

Part 1: Modular Python AI Email System
- EMAIL AGENT/: Core AI logic for generating context-aware emails.
- Fastapi/: REST API backend connecting the UI with the Email Agent.
- userinterface/: Interactive Streamlit web interface for users.
- fastmcp/: Optional MCP server integration layer.

How to Run (Python App):
1. Install dependencies: pip install -r requirements.txt
2. Start FastAPI backend: cd Fastapi && uvicorn main:app --reload
3. Launch Streamlit UI: cd userinterface && streamlit run app.py

GitHub Repository Link (Python AI Email Project):
https://github.com/17-abdullah-m/ai_project_submission

Part 2: n8n Outreach Email Automation Workflow
- Automates personalized outreach email drafting, lead/recipient handling, and automated sending via n8n nodes.

Part 3: Client Portal SaaS Web App
- A web-based client portal SaaS application.
- Live Link: https://client-flow-wine.vercel.app/

## Project Structure

```text
ai_project_submission/
├── EMAIL AGENT/        # Core AI logic for generating and formatting emails
├── Fastapi/            # Backend REST API connecting the UI with the Email Agent
├── userinterface/      # Streamlit web interface for user interaction
├── fastmcp/            # MCP server integration layer
├── n8n_workflow/       # Exported n8n outreach automation workflow (.json)
├── requirements.txt    # Required Python dependencies
└── README.md           # Project documentation
