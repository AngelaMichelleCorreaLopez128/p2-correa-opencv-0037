import os
import cv2
print("Angela Correa NC = 0037 NL = 14")
os.makedirs('resultados', exist_ok=True)
cap = cv2.VideoCapture(0)
ultimo_frame = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.putText(frame, 'Isaac Newton - 0037', (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    ultimo_frame = frame.copy()
    cv2.imshow('Captura de Video (Presiona Q para salir y guardar)', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

if ultimo_frame is not None:
    cv2.imwrite('resultados/15_captura_video.jpg', ultimo_frame)

cap.release()
cv2.destroyAllWindows()
print("Angela Correa NC = 0037 NL = 14")