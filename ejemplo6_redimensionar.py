
import cv2
import os

# 1. Cargar la imagen original
imagen = cv2.imread("imagenes/mi_imagen.jpg")

if imagen is None:
    print("Error: No se pudo cargar la imagen.")

else:
    # 2. Obtener dimensiones originales
    alto, ancho = imagen.shape[:2]

    print("Dimensiones originales:")
    print("Ancho:", ancho)
    print("Alto:", alto)

    # 3. Definir nuevo tamaño
    nuevo_ancho = 224
    nuevo_alto = 224

    # 4. Redimensionar imagen
    imagen_redimensionada = cv2.resize(
        imagen,
        (nuevo_ancho, nuevo_alto),
        interpolation=cv2.INTER_AREA
    )

    # 5. Mostrar dimensiones nuevas
    print("\nDimensiones nuevas:")
    print("Ancho:", nuevo_ancho)
    print("Alto:", nuevo_alto)

    # 6. Mostrar imagen original
    cv2.imshow("Imagen Original", imagen)

    # 7. Mostrar imagen redimensionada
    cv2.imshow(
        "Imagen Redimensionada",
        imagen_redimensionada
    )

    # 8. Crear carpeta de resultados
    os.makedirs("resultados", exist_ok=True)

    # 9. Guardar imagen
    cv2.imwrite(
        "resultados/imagen_redimensionada.jpg",
        imagen_redimensionada
    )

    print("\nImagen redimensionada correctamente.")

    # 10. Cerrar ventanas
    cv2.waitKey(0)
    cv2.destroyAllWindows()
