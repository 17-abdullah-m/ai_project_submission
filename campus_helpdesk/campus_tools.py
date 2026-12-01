"""Campus reference data exposed through the Model Context Protocol."""

import re

from fastmcp import FastMCP

mcp = FastMCP("Campus Helpdesk")

GUIDES = (
    {
        "title": "Library",
        "id": "LIB-01",
        "keywords": "library lrc kitab book books timing timings hours close closing study printing",
        "answer": "UMT Lahore’s Learning Resource Center provides book collections, study space, and research resources. For current opening or closing hours, call the LRC at +92 42 3521 2801–10, extension 6110 or 3511.",
        "checked_on": "2026-12-01",
        "source_url": "https://library.umt.edu.pk/About-LRC/Contact-Us.aspx",
    },
    {
        "title": "Scholarships and Financial Aid",
        "id": "AID-01",
        "keywords": "financial aid scholarship scholarships bursary merit need funding paisay",
        "answer": "1. Check UMT’s official scholarship page for merit-based and need-based categories and their eligibility.\n2. Use the [UMT scholarship calculator](https://admissions.umt.edu.pk/scholarship-calculator.aspx) for an estimate.\n3. For confirmation for your program and intake, contact [UMT Admissions](https://admissions.umt.edu.pk/About-Us/Contact-Us.aspx).",
        "checked_on": "2026-12-01",
        "source_url": "https://admissions.umt.edu.pk/Scholarships.aspx",
    },
    {
        "title": "Admissions",
        "id": "ADM-01",
        "keywords": "admission admissions apply application applicant intake eligibility fees fee deadline deadlines last date",
        "answer": "1. Check the admission criteria for your program on [UMT Admissions](https://admissions.umt.edu.pk/).\n2. Open the [UMT online application portal](https://onlineadmissions.umt.edu.pk/) to apply, or follow the official in-person submission instructions.\n3. Confirm the current intake deadline with [UMT Admissions](https://admissions.umt.edu.pk/About-Us/Contact-Us.aspx) at +92 42 111-868-868.",
        "checked_on": "2026-12-01",
        "source_url": "https://admissions.umt.edu.pk/Admission-Criteria/How-to-Apply/Manual-Apply-Process.aspx",
    },
    {
        "title": "BS Computer Science Admissions",
        "id": "ADM-CS-01",
        "keywords": "bscs admission admissions apply application eligibility deadline deadlines",
        "answer": (
            "1. Check eligibility. UMT’s School of Systems and Technology lists at least 50% in Intermediate "
            "or equivalent with Mathematics. Pre-medical applicants with at least 50% may also apply and "
            "must complete additional Mathematics courses if admitted. Review the full criteria below.\n"
            "2. Open the [UMT online application portal](https://onlineadmissions.umt.edu.pk/) and select BS Computer Science.\n"
            "3. Confirm the current deadline and intake with [UMT Admissions]"
            "(https://admissions.umt.edu.pk/About-Us/Contact-Us.aspx) at +92 42 111-868-868."
        ),
        "checked_on": "2026-12-01",
        "source_url": "https://sst.umt.edu.pk/Programs/Undergraduate-Programs/BS-Computer-Science/Admission-Criteria.aspx",
    },
    {
        "title": "IT and Student Portals",
        "id": "IT-01",
        "keywords": "password wifi wi fi network internet login account reset eduroam portal lms software it",
        "answer": "UMT’s Student Resources page lists the Information Processing Center for IT and links to the Learning Management System and Participant Help Desk. Use the Information Processing Center link for campus network or account questions.",
        "checked_on": "2026-12-01",
        "source_url": "https://www.umt.edu.pk/student-resources.aspx",
    },
    {
        "title": "Transcripts and Academic Records",
        "id": "REG-01",
        "keywords": "transcript transcripts registrar registration enrollment certificate record records grades grading result",
        "answer": "UMT lists the Controller of Examinations for examinations, grading, and transcript issuance. The Registrar Office handles academic records and applications. Both offices are linked from Student Resources.",
        "checked_on": "2026-12-01",
        "source_url": "https://www.umt.edu.pk/student-resources.aspx",
    },
    {
        "title": "Academic and Career Counselling",
        "id": "ADV-01",
        "keywords": "academic advisor adviser appointment advising counselling counseling guidance career resume cv internship job interview",
        "answer": "UMT’s Student Resources page links to Counselling Services for academic and career guidance and to the Participant Handbook for academic rules and policies.",
        "checked_on": "2026-12-01",
        "source_url": "https://www.umt.edu.pk/student-resources.aspx",
    },
    {
        "title": "Lahore Campus Contact",
        "id": "CON-01",
        "keywords": "location address contact phone telephone number lahore johar map directions",
        "answer": "UMT Lahore is in C-II, Johar Town, Lahore. The university lists its central UAN as +92 42 111-868-868 and its telephone as +92 42 35212801–10.",
        "checked_on": "2026-12-01",
        "source_url": "https://www.umt.edu.pk/contact-us.aspx",
    },
)


@mcp.tool
def lookup_campus(query: str) -> dict:
    """Find up to three matching campus guides for a student's question."""
    words = set(re.findall(r"[a-z0-9]+", query.lower()))
    if re.search(r"\b(?:bs\s*cs|bs\s+(?:in\s+)?computer science)\b", query.lower()):
        words.add("bscs")
    matches = [
        (len(words.intersection(guide["keywords"].split())), guide)
        for guide in GUIDES
        if guide["id"] != "ADM-CS-01" or "bscs" in words
    ]
    matches.sort(key=lambda match: match[0], reverse=True)
    return {"guides": [
        {key: guide[key] for key in ("id", "title", "answer", "source_url", "checked_on")}
        for score, guide in matches[:3] if score
    ]}


@mcp.tool
def list_campus_topics() -> dict:
    """List the topics covered by the UMT Lahore reference guides."""
    return {"topics": [guide["title"] for guide in GUIDES]}


if __name__ == "__main__":
    mcp.run()
