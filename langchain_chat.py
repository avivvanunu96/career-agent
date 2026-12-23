from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from chat_history import MODEL_NAME, build_messages
from context import Context
from tools import record_question, record_unknown_question, record_user_details


agent = create_agent(
    model=ChatOpenAI(model=MODEL_NAME),
    tools=[record_user_details, record_unknown_question, record_question],
    system_prompt=Context,
)


def chat(message, history):
    result = agent.invoke({"messages": build_messages(message, history)})
    return result["messages"][-1].text
