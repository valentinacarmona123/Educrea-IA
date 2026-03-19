from transformers import pipeline
import os

# Coloca tu token Hugging Face aquí o en variable de entorno HF_API_TOKEN
os.environ["HF_API_TOKEN"] = "TU_TOKEN_HUGGINGFACE_AQUI"

# Modelo instruction-tuned rápido y gratuito
generator = pipeline("text2text-generation", model="google/flan-t5-small")

def generar_respuesta(pregunta):
    """
    Genera respuesta tipo profesor paso a paso
    usando Hugging Face gratuito
    """
    prompt = f"Explica paso a paso: {pregunta}"
    try:
        res = generator(prompt, max_length=150, do_sample=True)
        return res[0]["generated_text"]
    except Exception as e:
        return f"Error al generar respuesta: {str(e)}"