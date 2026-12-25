from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

response = client.interactions.create(
    model="gemini-3.8-flash",
    input="Hello! Introduce yourself as my AI desktop assistant."
)

print(response.output_text)