import os 
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAI
from langchain_core.messages import HumanMessage,  AIMessage

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0.7
)

#store per-user memory sessions

session_memory_map={}  #dictionary

def get_response(session_id: str, user_query: str)->str:
    if session_id not in session_memory_map:
        session_memory_map[session_id] = []  # acts like buffer memory

    conversation = session_memory_map[session_id]

    # store user input
    conversation.append(("human", user_query))

    # get response
    response = llm.invoke(conversation)

    # store AI response
    conversation.append(("ai", response.content))

    return response.content









