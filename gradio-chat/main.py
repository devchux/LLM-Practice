import gradio as gr
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv('OLLAMA_BASE_URL'),
    api_key=os.getenv('OLLAMA_API_KEY')
)

system_message = "You are a helpful assistant."

def chat(message, history):
    chat_history = [{ 'role': h['role'], 'content': h['content'] } for h in history]
    messages = [
        { 'role': 'system', 'content': system_message, }
    ] + chat_history + [
        {'role': 'user', 'content': message}
    ]

    response = client.chat.completions.create(
        messages=messages,
        model='gpt-oss:20b',
        stream=True
    )

    full_response = ""
    for chunk in response:
        full_response += chunk.choices[0].delta.content or ''
        yield full_response


demo = gr.ChatInterface(
    fn=chat,
    type="messages",
    title="GPT ASSISTANT",
    description="Ask me anything!",
    examples=[
        "Who is an AI Engineer?",
        "Explain the transformer architecture",
        "Will AI replace software engineers?"
    ]
)

demo.launch()

