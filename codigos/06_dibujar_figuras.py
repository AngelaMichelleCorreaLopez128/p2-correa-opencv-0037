import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')

cv2.rectangle(imagen, (50, 50), (250, 250), (0, 255, 0), 3)
cv2.circle(imagen, (150, 150), 60, (255, 0, 0), 3)

cv2.imwrite('resultados/06_newton_figuras.jpg', imagen)
cv2.imshow('Isaac Newton - Figuras', imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")