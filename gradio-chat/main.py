import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv('OLLAMA_BASE_URL'),
    api_key=os.getenv('OLLAMA_API_KEY')
)

system_message = "You are a helpful assistant that responds in markdown without code blocks."

def message_gpt(message):
    messages=[
        {
            'role': 'system',
            'content': system_message,
        },
        {
            'role': 'user',
            'content': message,
        }
    ]
    response = client.chat.completions.create(
      messages=messages,
    model='gpt-oss:20b',
    stream=True
    )
    full_response = ""
    for chunk in response:
        full_response += chunk.choices[0].delta.content
        yield full_response

demo = gr.Interface(
    fn=message_gpt,
    title="GPT ASSISTANT",
    inputs=[gr.TextArea(label="Message", placeholder="Enter your message here")],
    outputs=[gr.Markdown(label="Response", height=400)],
    api_name="predict",
    examples=[
        "Who is an AI Engineer?",
        "Explain the transformer architecture",
        "Will AI replace software engineers?"
    ]
)

demo.launch()