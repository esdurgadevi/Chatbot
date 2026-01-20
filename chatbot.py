import os
from dotenv import load_dotenv
from groq import Groq
from rag import retrieve

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_answer(question):
    context = "\n".join(retrieve(question))

    prompt = f"""
You are a Chennai food guide chatbot.
Answer in simple English.

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
