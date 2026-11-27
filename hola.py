from dotenv import load_dotenv
load_dotenv()  # carga el .env antes de crear el cliente

from google import genai

client = genai.Client()
resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explícame en 2 frases qué es un agente de IA.",
)
print(resp.text)