from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from ai.chat import generar_respuesta
from utils.ocr import leer_texto_imagen
import shutil
from starlette.concurrency import run_in_threadpool

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/chat")
async def chat(pregunta: str):
    # Ejecutar Hugging Face en hilo para no bloquear la UI
    respuesta = await run_in_threadpool(generar_respuesta, pregunta)
    return {"respuesta": respuesta}

@app.post("/imagen")
async def procesar_imagen(file: UploadFile = File(...)):
    ruta = f"temp_{file.filename}"
    with open(ruta, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    texto = leer_texto_imagen(ruta)
    respuesta = await run_in_threadpool(generar_respuesta, texto)
    return {"texto_detectado": texto, "respuesta_ia": respuesta}