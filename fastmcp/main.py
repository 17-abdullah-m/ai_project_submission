import importlib.util
from pathlib import Path
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("UsmanEmailAgentMCP")

AGENT_FILE = Path(__file__).resolve().parent.parent / "EMAIL AGENT" / "main.py"


def _load_usman_email_agent():
    spec = importlib.util.spec_from_file_location("usman_email_agent_module", AGENT_FILE)
    if spec is None or spec.loader is None:
        raise ImportError(f"Email agent file nahi mili: {AGENT_FILE}")

    agent_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(agent_module)

    # Apne EMAIL AGENT/main.py ke asli function names yahan rakhein
    candidate_functions = (
        "draft_client_email",
        "send_project_update_email",
        "run_email_agent",
        "generate_email_response",
    )

    for func_name in candidate_functions:
        fn = getattr(agent_module, func_name, None)
        if callable(fn):
            return fn

    raise AttributeError(
        "EMAIL AGENT/main.py mein koi callable email function nahi mila "
        "(maslan 'draft_client_email' ya 'run_email_agent')."
    )


@mcp.tool()
def create_email_draft(
    recipient_email: str = "bilal.ahmed@techspark.pk",
    subject_topic: str = "Weekly Sprint & Deployment Update",
    key_notes: str = "API routes tested, Streamlit UI connected, final submission pending",
) -> str:
    """EMAIL AGENT/main.py ka asli function chala kar email draft banata hai."""
    agent_fn = _load_usman_email_agent()
    prompt_text = (
        f"Recipient: {recipient_email}\n"
        f"Subject: {subject_topic}\n"
        f"Notes: {key_notes}"
    )
    response = agent_fn(prompt_text)
    return str(response)


if __name__ == "__main__":
    mcp.run()