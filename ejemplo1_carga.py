
import cv2

# 1. Cargar la imagen
imagen = cv2.imread("imagenes/mi_imagen.jpg", cv2.IMREAD_COLOR)

# 2. Comprobar que la imagen exista
if imagen is None:
    print("Error: No se pudo cargar la imagen.")
else:

    # 3. Obtener dimensiones
    alto, ancho, canales = imagen.shape

    print("Imagen cargada correctamente")
    print("Alto:", alto)
    print("Ancho:", ancho)
    print("Canales:", canales)

    # 4. Mostrar imagen
    cv2.imshow("Ejemplo 1 - Carga de imagen", imagen)

    # 5. Esperar una tecla
    cv2.waitKey(0)

    # 6. Cerrar ventanas
    cv2.destroyAllWindows()
