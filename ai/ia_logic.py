
import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def responder_pregunta(texto: str) -> str:
    """
    Función que envía la pregunta a OpenAI GPT-3.5-turbo (nueva versión de la API).
    """
    if not openai.api_key:
        return "Error: no se ha configurado la API Key de OpenAI."

    try:
        respuesta = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un profesor experto que explica todo paso a paso."},
                {"role": "user", "content": texto}
            ],
            temperature=0.7,
            max_tokens=500
        )
        return respuesta.choices[0].message.content.strip()
    except Exception as e:
        return f"Error al generar respuesta: {str(e)}"