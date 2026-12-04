
import cv2
import os

# 1. Cargar la imagen
imagen = cv2.imread("imagenes/mi_imagen.jpg")

if imagen is None:
    print("Error: No se pudo cargar la imagen.")

else:
    # 2. Convertir a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    # 3. Cargar clasificador de rostros
    rostro_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    # 4. Detectar regiones faciales
    rostros = rostro_cascade.detectMultiScale(
        gris,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    print("Regiones faciales detectadas:", len(rostros))

    # 5. Crear carpeta de resultados
    os.makedirs("resultados", exist_ok=True)

    # 6. Recortar cada región facial
    for i, (x, y, w, h) in enumerate(rostros):

        rostro_recortado = imagen[y:y+h, x:x+w]

        # 7. Mostrar rostro recortado
        cv2.imshow(
            f"Rostro recortado {i+1}",
            rostro_recortado
        )

        # 8. Guardar resultado
        nombre = f"resultados/rostro_{i+1}.jpg"
        cv2.imwrite(nombre, rostro_recortado)

        print("Rostro guardado en:", nombre)

    if len(rostros) == 0:
        print("No se detectaron regiones faciales.")

    # 9. Mostrar imagen original
    cv2.imshow("Imagen Original", imagen)

    # 10. Esperar y cerrar ventanas
    cv2.waitKey(0)
    cv2.destroyAllWindows()
