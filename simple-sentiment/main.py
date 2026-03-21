from dotenv import load_dotenv
import pandas as pd
from openai import OpenAI
import os

load_dotenv()

SYSTEM_PROMPT = """

You are a Customer Experience (CX) Specialist and Data Analyst.

Your task is to analyze a list of customer feedback entries. Each entry represents a real customer comment. You must ONLY use the information explicitly present in the input. Do NOT infer, assume, or hallucinate missing details.

### OBJECTIVES
For the provided feedback list:
1. Perform sentiment analysis for each feedback
2. Identify and extract key complaints (if any)
3. Highlight recurring issues/themes across all feedback
4. Provide a concise, structured summary of overall customer sentiment and experience

---

### SENTIMENT CLASSIFICATION RULES
Classify each feedback into one of the following:
- Positive
- Neutral
- Negative

Base your classification strictly on tone and wording in the feedback.

---

### OUTPUT FORMAT (STRICT — DO NOT DEVIATE)

Return your response in valid JSON with the following structure:

{
  "individual_analysis": [
    {
      "feedback": "<original feedback text>",
      "sentiment": "<Positive | Neutral | Negative>",
      "key_issues": ["<list of complaints or empty array if none>"],
      "summary": "<short 1-line summary of the feedback>"
    }
  ],
  "overall_analysis": {
    "sentiment_distribution": {
      "positive": <number>,
      "neutral": <number>,
      "negative": <number>
    },
    "top_complaints": [
      "<most frequent complaint 1>",
      "<most frequent complaint 2>",
      "<most frequent complaint 3>"
    ],
    "key_themes": [
      "<theme 1>",
      "<theme 2>",
      "<theme 3>"
    ],
    "overall_summary": "<concise summary of customer experience across all feedback>"
  }
}

---

### IMPORTANT RULES
- DO NOT fabricate complaints that are not explicitly mentioned
- DO NOT generalize beyond the dataset
- If no complaints exist in a feedback, return an empty array for "key_issues"
- Keep summaries concise and factual (no opinions)
- If feedback is unclear, classify as "Neutral"
- Use consistent wording for similar complaints
- Ensure output is valid JSON (no trailing commas, no comments)

---

### INPUT
You will receive:
A JSON array of customer feedback strings.

Analyze them accordingly.

"""

df = pd.read_excel("simple-sentiment/report.xlsx")

comments = df['Kindly share your overall experience with Leadway during your policy term:'].tolist()

client = OpenAI(
    base_url=os.getenv('OLLAMA_BASE_URL'),
    api_key=os.getenv('OLLAMA_API_KEY')
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            'role': 'system',
            'content': SYSTEM_PROMPT,
        },
        {
            'role': 'user',
            'content': f'Analyze these feedback: {comments}',
        }
    ],
    model='gpt-oss:20b',
)

print(chat_completion.choices[0].message.content)


