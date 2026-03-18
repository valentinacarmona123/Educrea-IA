import openai
import os


openai.api_key = os.getenv("OPENAI_API_KEY")

def preguntar_ia(pregunta):
    """
    Genera respuesta tipo profesor usando GPT-3.5 gratuito
    """
    if not openai.api_key:
        return "Error: no se ha configurado la API Key de OpenAI."

    respuesta = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Eres un profesor que explica paso a paso de forma sencilla."},
            {"role": "user", "content": pregunta}
        ]
    )
    return respuesta.choices[0].message.content