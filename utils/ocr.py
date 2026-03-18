import pytesseract
from PIL import Image
import cv2

# Cambia esta ruta si instalaste Tesseract en otro lugar
pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

def leer_texto_imagen(ruta):
    img = cv2.imread(ruta)

    if img is None:
        return "Error: no se pudo leer la imagen"

    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, umbral = cv2.threshold(gris, 150, 255, cv2.THRESH_BINARY)
    cv2.imwrite("temp.jpg", umbral)

    imagen = Image.open("temp.jpg")
    texto = pytesseract.image_to_string(imagen, lang="eng")

    return texto