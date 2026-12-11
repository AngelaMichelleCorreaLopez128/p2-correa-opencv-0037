import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
grises = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
_, umbral = cv2.threshold(grises, 127, 255, cv2.THRESH_BINARY)

cv2.imwrite('resultados/10_newton_umbral.jpg', umbral)
cv2.imshow('Isaac Newton - Umbralizacion', umbral)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")