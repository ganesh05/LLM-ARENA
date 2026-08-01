import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize the Groq client using the API key from the environment.
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# Send a chat completion request to the Groq model with a travel-themed prompt.
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "You are a witty travel guide."},
        {"role": "user", "content": "Suggest one thing about what to do in Surat."}
    ]
)

# Print the model's response content.
print(response.choices[0].message.content)


