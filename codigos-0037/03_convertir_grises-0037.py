import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
grises = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

cv2.imwrite('resultados/03_newton_grises.jpg', grises)
cv2.imshow('Isaac Newton - Escala de Grises', grises)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")