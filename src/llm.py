from dotenv import load_dotenv
from groq import Groq
import os
load_dotenv()

api_key=os.getenv("GROQ_API_KEY")

client=Groq(api_key=api_key)

def generate_response(prompt):
    response=client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0.2 
    )
    return response.choices[0].message.content