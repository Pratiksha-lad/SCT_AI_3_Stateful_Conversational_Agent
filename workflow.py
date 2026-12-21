
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq

from config import GROQ_API_KEY, MODEL_NAME
from memory.long_term import save_memory, search_memory


class ChatState(TypedDict):
    user_id: str
    message: str
    history: list
    response: str


llm = ChatGroq(
    model=MODEL_NAME,
    groq_api_key=GROQ_API_KEY,
    temperature=0.3
)


def chatbot_node(state: ChatState):
    user_id = state["user_id"]
    message = state["message"]

    memories = search_memory(user_id, message)

    context = "\n".join(memories)

    prompt = f"""
    You are a helpful conversational assistant.
    
    Remembered information:
    {context}

    Conversation history:
    {state["history"]}

    User message:
    {message}

    Answer naturally and use remembered information when relevant.
    """

    result = llm.invoke(prompt)

    save_memory(user_id, message)

    return {"response": result.content}


builder = StateGraph(ChatState)

builder.add_node("chatbot", chatbot_node)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

chatbot = builder.compile()
