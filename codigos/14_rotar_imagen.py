import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
rotada = cv2.rotate(imagen, cv2.ROTATE_90_CLOCKWISE)

cv2.imwrite('resultados/14_newton_rotada.jpg', rotada)
cv2.imshow('Isaac Newton - Rotada 90 grados', rotada)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")