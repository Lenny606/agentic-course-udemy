from dotenv import load_dotenv
from openai import OpenAI
import os
from IPython.display import display, HTML, Markdown

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Hello, how are you?"}
    ]
)

display(Markdown(response.choices[0].message.content))