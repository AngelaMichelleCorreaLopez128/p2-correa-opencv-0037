import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
grises = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
_, umbral = cv2.threshold(grises, 127, 255, cv2.THRESH_BINARY)

contornos, _ = cv2.findContours(umbral, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(imagen, contornos, -1, (0, 255, 0), 2)

print(f"Total de contornos encontrados: {len(contornos)}")
cv2.imwrite('resultados/11_newton_contornos.jpg', imagen)
cv2.imshow('Isaac Newton - Contornos', imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")