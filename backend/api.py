# backend/api.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from ai.ia_logic import responder_pregunta

app = FastAPI(title="Educrea-IA App")

# Permitir requests desde cualquier origen (para la interfaz web)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo para POST /preguntar
class Pregunta(BaseModel):
    texto: str

@app.post("/preguntar")
def preguntar(pregunta: Pregunta):
    respuesta = responder_pregunta(pregunta.texto)
    return {"respuesta": respuesta}

# Servir carpeta static para la interfaz web
app.mount("/static", StaticFiles(directory="backend/static"), name="static")

# Página principal
@app.get("/")
def home():
    return FileResponse("backend/static/index.html")