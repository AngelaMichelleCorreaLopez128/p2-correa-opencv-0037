import cv2
print("Angela Correa NC = 0037 NL = 14")
imagen = cv2.imread('imagenes/Newton0037.jpg')

if imagen is None:
    print("Error: No se pudo cargar la imagen.")
else:
    print("Imagen cargada correctamente.")
    print(f"Dimensiones (Alto, Ancho, Canales): {imagen.shape}")
print("Angela Correa NC = 0037 NL = 14")