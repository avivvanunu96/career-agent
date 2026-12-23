from pathlib import Path
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr

load_dotenv(Path(__file__).parent / ".env", override=True)

from openai_chat import chat
# To use LangChain instead, replace the import above with:
# from langchain_chat import chat

if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        cache_examples=False,
        title="Aviv Vanunu's Career Chatbot",
        description="Talk to my AI about my career",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
