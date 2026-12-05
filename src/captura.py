"""Acesso a webcam.

- listar_cameras(): cameras de 0 a 4 que abrem.
- ler_quadro(): le um quadro espelhado, ou None se falhar.

"""

import cv2


def listar_cameras(maximo=5):
    encontradas = []
    for numero in range(maximo):
        camera = cv2.VideoCapture(numero)
        if camera.isOpened():
            encontradas.append(numero)
        camera.release()
    return encontradas


def ler_quadro(camera):
    ok, quadro = camera.read()
    return cv2.flip(quadro, 1) if ok else None
