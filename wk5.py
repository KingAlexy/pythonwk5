# wk5mini

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

with open("my_document.txt", "r", encoding="utf-8") as file:
    story = file.read()

print("sending story to the API")

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

print("Sending story to GroqAPI...")

chat_completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "user", "content": f"Summarize the following story in 2 sentences: {story}"}
    ]
)
print("\nResponse from Groq's Summary:")
summary_text = chat_completion.choices[0].message.content

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(summary_text)
    
print("Summary saved Successfully to summary.txt")