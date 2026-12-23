MODEL_NAME = "gpt-5.5"


def build_messages(message, history):
    messages = []
    for item in history:
        content = item["content"]
        if isinstance(content, list):
            if any(part["type"] != "text" for part in content):
                raise ValueError("Only text chat history is supported.")
            content = "\n".join(part["text"] for part in content)
        messages.append({"role": item["role"], "content": content})
    messages.append({"role": "user", "content": message})
    return messages
