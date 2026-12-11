import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')
desenfocada = cv2.GaussianBlur(imagen, (15, 15), 0)

cv2.imwrite('resultados/08_newton_desenfoque.jpg', desenfocada)
cv2.imshow('Isaac Newton - Desenfoque', desenfocada)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")