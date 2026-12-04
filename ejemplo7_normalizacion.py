
import cv2
import numpy as np
import os

# 1. Cargar la imagen
imagen = cv2.imread("imagenes/mi_imagen.jpg")

if imagen is None:
    print("Error: No se pudo cargar la imagen.")

else:
    # 2. Convertir la imagen a escala de grises
    imagen_gris = cv2.cvtColor(
        imagen,
        cv2.COLOR_BGR2GRAY
    )

    # 3. Normalizar los valores de los pixeles
    imagen_normalizada = cv2.normalize(
        imagen_gris,
        None,
        alpha=0,
        beta=1,
        norm_type=cv2.NORM_MINMAX,
        dtype=cv2.CV_32F
    )

    # 4. Mostrar valores originales
    print("Valores originales:")
    print("Minimo:", np.min(imagen_gris))
    print("Maximo:", np.max(imagen_gris))

    # 5. Mostrar valores normalizados
    print("\nValores normalizados:")
    print("Minimo:", np.min(imagen_normalizada))
    print("Maximo:", np.max(imagen_normalizada))

    # 6. Mostrar imagen original
    cv2.imshow("Imagen Original", imagen_gris)

    # 7. Mostrar imagen normalizada
    cv2.imshow(
        "Imagen Normalizada",
        imagen_normalizada
    )

    # 8. Crear carpeta de resultados
    os.makedirs("resultados", exist_ok=True)

    # 9. Guardar imagen normalizada
    cv2.imwrite(
        "resultados/imagen_normalizada.jpg",
        imagen_normalizada * 255
    )

    print("\nImagen normalizada correctamente.")

    # 10. Cerrar ventanas
    cv2.waitKey(0)
    cv2.destroyAllWindows()
