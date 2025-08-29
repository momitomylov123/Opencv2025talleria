import cv2

# Cargar imagen
imagen = cv2.imread("descarga.jpg")

# Convertir a escala de grises
gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

# Convertir a HSV (tono, saturación, valor)
hsv = cv2.cvtColor(imagen, cv2.COLOR_BGR2HSV)

# Mostrar las conversiones
cv2.imshow("Original", imagen)
cv2.imshow("Escala de grises", gris)
cv2.imshow("Espacio de color HSV", hsv)

cv2.waitKey(0)
cv2.destroyAllWindows()
