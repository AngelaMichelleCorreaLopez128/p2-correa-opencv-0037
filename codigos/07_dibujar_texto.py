import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
imagen = cv2.imread('imagenes/Newton0037.jpg')

cv2.putText(
    imagen,
    'Isaac Newton - 0037',
    (30, 50),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 255, 255),
    2
)

cv2.imwrite('resultados/07_newton_texto.jpg', imagen)
cv2.imshow('Isaac Newton - Texto', imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")