import gradio as gr
import os
from dotenv import load_dotenv
from openai import OpenAI
import json
import requests

load_dotenv()

weather_url = os.getenv('WEATHER_URL')

client = OpenAI(
    base_url=os.getenv('OLLAMA_BASE_URL'),
    api_key=os.getenv('OLLAMA_API_KEY')
)

system_message = """
    You are a helpful weather assistant. Give short courteous answers, no more than 1 sentence. 
    Always be polite, professional and accurate. 
    If you don't know the answer, say so.
"""

def format_forcast(data):
    days = []
    winds = []
    temperatures = []
    for item in data:
        days.append(item['day'])
        winds.append(item['wind'])
        temperatures.append(item['temperature'])

    return [days, winds, temperatures]

def get_weather(city: str):
    response = requests.get(f"{weather_url}/{city}")
    data = response.json()
    forcast = format_forcast(data['forecast'])
    return f"""
    The weather condition in {city} is {data['description']} with a temperature of {data['temperature']} and wind, {data['wind']}.
    Forecast for {', '.join(forcast[0])} are {', '.join(forcast[1])} winds and {', '.join(forcast[2])} temperatures repectively.
    """

tools = [
    {
        'type': 'function',
        'function': {
            'name': 'get_weather',
            'description': 'Get the weather for a specific city',
            'parameters': {
                'type': 'object',
                'properties': {
                    'city': {
                        'type': 'string',
                        'description': 'The city to get the weather for'
                    }
                },
                'required': ['city']
            }
        }
    }
]

def handle_tool_calls(message):
    responses = []
    for tool_call in message.tool_calls:
        if tool_call.function.name == "get_weather":
            arguments = json.loads(tool_call.function.arguments)
            city = arguments.get('city')
            weather_details = get_weather(city)
            responses.append({
                "role": "tool",
                "content": weather_details,
                "tool_call_id": tool_call.id
            })
    return responses
    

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
        tools=tools
    )

    while response.choices[0].finish_reason=="tool_calls":
        message = response.choices[0].message
        responses = handle_tool_calls(message)
        messages.append(message)
        messages.extend(responses)
        response = client.chat.completions.create(model='gpt-oss:20b', messages=messages, tools=tools)
    
    return response.choices[0].message.content


demo = gr.ChatInterface(
    fn=chat,
    type="messages",
    title="WeatherGPT",
    description="Ask me about the weather!",
)

demo.launch()