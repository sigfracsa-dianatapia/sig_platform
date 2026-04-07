import os
from dotenv import load_dotenv
from openai import OpenAI

# Cargar variables de entorno
load_dotenv()

# Obtener la API Key
api_key = os.getenv("OPENAI_API_KEY")

# Inicializar cliente
client = OpenAI(api_key=api_key)

def analizar(descripcion):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Analiza este incidente y sugiere acción: {descripcion}"}]
    )
    return response.choices[0].message.content