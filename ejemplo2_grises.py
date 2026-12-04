
import cv2

# 1. Cargar la imagen original
imagen = cv2.imread("imagenes/mi_imagen.jpg")

# 2. Comprobar que se haya cargado correctamente
if imagen is None:
    print("Error: No se pudo cargar la imagen.")

else:
    # 3. Convertir la imagen a escala de grises
    imagen_gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    # 4. Mostrar imagen original
    cv2.imshow("Imagen Original", imagen)

    # 5. Mostrar imagen en escala de grises
    cv2.imshow("Imagen en Escala de Grises", imagen_gris)

    # 6. Mostrar dimensiones
    print("Imagen original:", imagen.shape)
    print("Imagen en escala de grises:", imagen_gris.shape)

    # 7. Guardar resultado
    cv2.imwrite("resultados/imagen_grises.jpg", imagen_gris)

    print("Imagen convertida y guardada correctamente.")

    # 8. Esperar una tecla y cerrar ventanas
    cv2.waitKey(0)
    cv2.destroyAllWindows()
