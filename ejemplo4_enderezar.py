
import cv2

# 1. Cargar la imagen
imagen = cv2.imread("imagenes/mi_imagen.jpg")

if imagen is None:
    print("Error: No se pudo cargar la imagen.")

else:
    # 2. Obtener dimensiones
    alto, ancho = imagen.shape[:2]

    # 3. Calcular el centro de la imagen
    centro = (ancho // 2, alto // 2)

    # 4. Definir el angulo de rotacion
    angulo = 15

    # 5. Crear la matriz de rotacion
    matriz = cv2.getRotationMatrix2D(
        centro,
        angulo,
        1.0
    )

    # 6. Aplicar la rotacion
    imagen_rotada = cv2.warpAffine(
        imagen,
        matriz,
        (ancho, alto)
    )

    # 7. Mostrar imagen original
    cv2.imshow("Imagen Original", imagen)

    # 8. Mostrar imagen rotada
    cv2.imshow("Imagen Rotada", imagen_rotada)

    # 9. Guardar resultado
    cv2.imwrite(
        "resultados/imagen_rotada.jpg",
        imagen_rotada
    )

    print("Imagen rotada correctamente.")
    print("Angulo aplicado:", angulo, "grados")

    # 10. Cerrar ventanas
    cv2.waitKey(0)
    cv2.destroyAllWindows()
