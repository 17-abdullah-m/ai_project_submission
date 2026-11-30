# AI Email Assistant & Outreach Automation

This project is an AI-powered email drafting and outreach automation system consisting of two main parts: a modular Python web application and an n8n outreach workflow.

---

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
