import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
volteada = cv2.flip(imagen, 1)

cv2.imwrite('resultados/13_newton_volteada.jpg', volteada)
cv2.imshow('Isaac Newton - Volteada', volteada)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")