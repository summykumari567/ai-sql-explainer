import os
from dotenv import load_dotenv
from openai import OpenAI
from src.prompts import get_prompt

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def explain_sql(sql_query):

    prompt = get_prompt(sql_query)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content