from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
response = client.completions.create(
    model="gpt-3.5-turbo",
    prompt="what is openai"
)
print(response)
