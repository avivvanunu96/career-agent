from agents import Agent, RunConfig, Runner, function_tool

from chat_history import MODEL_NAME, build_messages
from context import Context
from tools import record_question, record_unknown_question, record_user_details


agent = Agent(
    name="Aviv Vanunu's Career Chatbot",
    instructions=Context,
    tools=[
        function_tool(record_user_details),
        function_tool(record_unknown_question),
        function_tool(record_question),
    ],
    model=MODEL_NAME,
)


def chat(message, history):
    result = Runner.run_sync(
        agent,
        build_messages(message, history),
        run_config=RunConfig(
            workflow_name="Career chatbot",
            trace_include_sensitive_data=False,
        ),
    )
    return result.final_output
