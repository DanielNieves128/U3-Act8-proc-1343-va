import cv2
# 1. Cargar la imagen
imagen = cv2.imread("imagenes/mi_imagen.jpg")
if imagen is None:
    print("Error: No se pudo cargar la imagen.")
else:
    # 2. Convertir la imagen a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    # 3. Cargar clasificadores Haar Cascade
    rostro_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    ojos_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_eye.xml"
    )

    # 4. Detectar regiones faciales
    rostros = rostro_cascade.detectMultiScale(
        gris,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    print("Regiones faciales detectadas:", len(rostros))

    # 5. Dibujar rectángulos alrededor de las regiones
    for (x, y, w, h) in rostros:
        cv2.rectangle(
            imagen,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # 6. Buscar ojos dentro de cada región
        region_gris = gris[y:y+h, x:x+w]
        region_color = imagen[y:y+h, x:x+w]

        ojos = ojos_cascade.detectMultiScale(
            region_gris,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(15, 15)
        )

        print("Regiones de ojos detectadas:", len(ojos))

        for (ox, oy, ow, oh) in ojos:
            cv2.rectangle(
                region_color,
                (ox, oy),
                (ox + ow, oy + oh),
                (255, 0, 0),
                2
            )

    # 7. Mostrar resultado
    cv2.imshow("Deteccion de regiones faciales", imagen)

    # 8. Esperar y cerrar
    cv2.waitKey(0)
    cv2.destroyAllWindows()