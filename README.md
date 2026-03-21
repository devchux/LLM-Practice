# LLM Practice

This repository contains four simple python-based LLM projects that leverage the OpenAI Python SDK to interact with varying endpoints.

1. **`gradio-assistant`**: A web-based prompt-response AI interface with streaming capabilities built with Gradio.
2. **`gradio-chat`**: A fully-fledged conversational AI web interface leveraging Gradio's specialized ChatInterface to maintain chat history.
3. **`simple-sentiment`**: A script for processing customer feedback from an Excel sheet to perform structured sentiment analysis.
4. **`weather-ai`**: A weather forecasting AI assistant capable of performing functional tool calls to external REST APIs for fetching weather data.

---

## Prerequisites
- Python 3.9+ 
- `pip` package manager

## Setup Instructions

1. **Navigate to the setup directory**
   ```bash
   cd "LLM Practice"
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On MacOS/Linux
   # or `venv\Scripts\activate` on Windows
   ```

3. **Install Dependencies**
   Install the necessary packages via the provided `requirements.txt` file.
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables Configuration**
   Create a `.env` file in the root directory and add the necessary API configurations for your LLM provider.
   ```env
   OLLAMA_API_KEY=your_api_key_here
   OLLAMA_BASE_URL=https://ollama.com/v1 # Replace with your target endpoint
   WEATHER_URL=http://goweather.xyz/weather/ # Used for the weather-ai project
   ```

---

## Running the Projects

### 1. Gradio Assistant (`gradio-assistant`)
A web interface acting as a general-purpose prompt-response AI assistant, featuring streaming responses and prompt examples.

**Execution:**
```bash
python gradio-assistant/main.py
```
*After running the command, check your terminal for the local URL (typically `http://localhost:7860`) to view the UI in your web browser.*

### 2. Gradio Chat (`gradio-chat`)
A comprehensive conversational interface built with Gradio's `ChatInterface`. It preserves chat history and context throughout the conversation, and features streaming responses.

**Execution:**
```bash
python gradio-chat/main.py
```
*After running the command, check your terminal for the local URL.*

### 3. Simple Sentiment Analysis (`simple-sentiment`)
A script that ingests an Excel dataset at `simple-sentiment/report.xlsx`, analyzes customer feedback, and outputs a formatted JSON summary containing key issues, overall sentiment distribution, and themes directly into the terminal.

**Execution:**
```bash
python simple-sentiment/main.py
```

### 4. Weather AI (`weather-ai`)
An LLM powered interface that utilizes function calling to dynamically fetch live weather forecasts from a public REST API based on the user's queries.

**Execution:**
```bash
python weather-ai/main.py
```
*After running the command, check your terminal for the local URL (typically `http://localhost:7860`).*
