"""Campus reference data exposed through the Model Context Protocol."""

import re

from fastmcp import FastMCP

mcp = FastMCP("Campus Helpdesk")

GUIDES = (
    {
        "title": "Library",
        "id": "LIB-01",
        "keywords": "library kitab book books timing hours closing study printing",
        "answer": "The library opens Monday–Friday, 8 am–8 pm, and Saturday, 10 am–4 pm. Bring your student ID to borrow books. The study rooms are on the second floor.",
    },
    {
        "title": "Financial Aid",
        "id": "AID-01",
        "keywords": "financial aid scholarship scholarships bursary fees fee funding payment paisay",
        "answer": "Open Student Portal → Financial Aid → New Application. Prepare your enrollment letter and supporting financial documents. The aid office is in Student Services, room 104.",
    },
    {
        "title": "IT Help Desk",
        "id": "IT-01",
        "keywords": "it password wifi wi fi network internet login account reset eduroam portal",
        "answer": "For campus Wi-Fi, select Campus-Student and sign in with your student account. For a forgotten password, use the reset link on the portal sign-in page. The IT desk is in Technology Hall, room 012.",
    },
    {
        "title": "Student Records",
        "id": "REG-01",
        "keywords": "transcript registrar registration enrollment certificate record records course",
        "answer": "Request a transcript in Student Portal → Student Records → Transcript Request. Demo turnaround is three working days. The registrar is in Administration, room 201.",
    },
    {
        "title": "Academic Advising",
        "id": "ADV-01",
        "keywords": "academic advisor adviser advisor appointment advising timetable guidance plan",
        "answer": "Use Student Portal → Advising to request an appointment. Bring your draft timetable and questions about degree requirements. Walk-in hours are Tuesday and Thursday, 1–3 pm.",
    },
    {
        "title": "Career Center",
        "id": "CAR-01",
        "keywords": "career resume cv internship internships job jobs interview",
        "answer": "The Career Center offers CV reviews and interview practice. Open Student Portal → Careers to see workshops. Find the center in Student Services, room 110.",
    },
)


@mcp.tool
def lookup_campus(query: str) -> dict:
    """Find up to three matching campus guides for a student's question."""
    words = set(re.findall(r"[a-z0-9]+", query.lower()))
    matches = [
        (len(words.intersection(guide["keywords"].split())), guide)
        for guide in GUIDES
    ]
    matches.sort(key=lambda match: match[0], reverse=True)
    return {"guides": [
        {key: guide[key] for key in ("id", "title", "answer")}
        for score, guide in matches[:3] if score
    ]}


@mcp.tool
def list_campus_topics() -> dict:
    """List the topics covered by the sample campus handbook."""
    return {"topics": [guide["title"] for guide in GUIDES]}


if __name__ == "__main__":
    mcp.run()
