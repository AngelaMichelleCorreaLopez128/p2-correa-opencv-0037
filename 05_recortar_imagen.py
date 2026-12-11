import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
alto, ancho, _ = imagen.shape

recorte = imagen[int(alto*0.2):int(alto*0.8), int(ancho*0.2):int(ancho*0.8)]

cv2.imwrite('resultados/05_newton_recorte.jpg', recorte)
cv2.imshow('Isaac Newton - Recorte', recorte)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")