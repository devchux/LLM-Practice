# LLM Practice

This repository contains two simple python-based LLM projects that leverage the OpenAI Python SDK to interact with varying endpoints.

1. **`gradio-chat`**: A web-based conversational AI interface built with Gradio.
2. **`simple-sentiment`**: A script for processing customer feedback from an Excel sheet to perform structured sentiment analysis.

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
   ```

---

## Running the Projects

### 1. Gradio Chat (`gradio-chat`)
A web interface acting as a general-purpose AI chat assistant.

**Execution:**
```bash
python gradio-chat/main.py
```
*After running the command, check your terminal for the local URL (typically `http://localhost:7860`) to view the UI in your web browser.*

### 2. Simple Sentiment Analysis (`simple-sentiment`)
A script that ingests an Excel dataset at `simple-sentiment/report.xlsx`, analyzes customer feedback, and outputs a formatted JSON summary containing key issues, overall sentiment distribution, and themes directly into the terminal.

**Execution:**
```bash
python simple-sentiment/main.py
```
