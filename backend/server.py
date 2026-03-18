from fastapi import FastAPI, UploadFile, File
from ai.chat import preguntar_ia
from utils.ocr import leer_texto_imagen
import shutil

app = FastAPI()

@app.get("/")
def home():
    return {"Educrea-IA funcionando (GPT-3.5 local)"}

@app.get("/chat")
def chat(pregunta: str):
    respuesta = preguntar_ia(pregunta)
    return {"respuesta": respuesta}

@app.post("/imagen")
def procesar_imagen(file: UploadFile = File(...)):
    ruta = f"temp_{file.filename}"

    with open(ruta, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 1. OCR
    texto = leer_texto_imagen(ruta)

    # 2. IA
    respuesta = preguntar_ia(f"Resuelve esto paso a paso: {texto}")

    return {
        "texto_detectado": texto,
        "respuesta_ia": respuesta
    }