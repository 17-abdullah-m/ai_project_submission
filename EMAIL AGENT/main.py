from typing import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SerpAPIWrapper
from langgraph.graph import StateGraph, END

GEMINI_KEY = "AIzaSy-sample-gemini-key-001"
SERPAPI_KEY = "serpapi-sample-key-001"
TO_EMAIL = "admalik2006@gmail.com"

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=GEMINI_KEY)
search = SerpAPIWrapper(serpapi_api_key=SERPAPI_KEY)


class State(TypedDict):
    email: str
    query: str
    info: str
    message: str


def find_info(state):
    notes = [
        "Team sync is scheduled for tomorrow at 11 AM.",
        "Task list has been updated for the weekly review.",
        "Pending notes were checked and cleared.",
    ]
    return {"info": notes[0]}


def write_mail(state):
    text = f"Hi,\n\nSharing a quick update on {state['query']}: {state['info']}\n\nThanks"
    return {"message": text}


def send_mail(state):
    print("Sending to:", state["email"])
    print(state["message"])
    return state


workflow = StateGraph(State)
workflow.add_node("find_info", find_info)
workflow.add_node("write_mail", write_mail)
workflow.add_node("send_mail", send_mail)

workflow.set_entry_point("find_info")
workflow.add_edge("find_info", "write_mail")
workflow.add_edge("write_mail", "send_mail")
workflow.add_edge("send_mail", END)

app = workflow.compile()

if __name__ == "__main__":
    app.invoke({
        "email": TO_EMAIL,
        "query": "project update",
        "info": "",
        "message": "",
    })