import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')

cv2.imwrite('resultados/02_newton_mostrada.jpg', imagen)
cv2.imshow('Isaac Newton - Original', imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")