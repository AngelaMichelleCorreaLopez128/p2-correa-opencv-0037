import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
redimensionada = cv2.resize(imagen, (400, 400))

cv2.imwrite('resultados/04_newton_redimensionada.jpg', redimensionada)
cv2.imshow('Isaac Newton - Redimensionada', redimensionada)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")