import os
import cv2
import numpy as np
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
hsv = cv2.cvtColor(imagen, cv2.COLOR_BGR2HSV)

bajo = np.array([100, 100, 50])
alto = np.array([130, 255, 255])

mascara = cv2.inRange(hsv, bajo, alto)
resultado = cv2.bitwise_and(imagen, imagen, mask=mascara)

cv2.imwrite('resultados/12_newton_color.jpg', resultado)
cv2.imshow('Isaac Newton - Deteccion de Color', resultado)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")