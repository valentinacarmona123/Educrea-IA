import pytesseract
from PIL import Image
import cv2

pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract"

# CAMBIA esto por el nombre REAL de tu imagen
ruta_imagen = "/Users/valen2201/Downloads/imagen.jpg"

img = cv2.imread(ruta_imagen)

if img is None:
    print("ERROR: No se encontró la imagen")
    exit()

gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

_, umbral = cv2.threshold(gris, 150, 255, cv2.THRESH_BINARY)

cv2.imwrite("temp.jpg", umbral)

imagen = Image.open("temp.jpg")

texto = pytesseract.image_to_string(imagen, lang="eng")

print("TEXTO DETECTADO:")
print(texto)