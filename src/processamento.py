"""
Etapas do processamento, executadas em ordem por processar():

1. suavizar: filtro Gaussiano contra ruido.
2. para_hsv: separa cor (H) de brilho (V), tolerando variacoes de luz.
3. mascara: branco onde H, S e V estao nos limites; se H min > H max, une [H min, 179] e [0, H max] (vermelho).
4. morfologia: abertura remove pontos soltos; fechamento preenche buracos.
5. maior_contorno: maior regiao da cor, ignorando areas < AREA_MINIMA.
6. centro: centroide pelos momentos (m10/m00, m01/m00).

Fora do fluxo:

- amostrar(): mediana do HSV em volta de um ponto, usada na calibracao.
- limites_da_amostra(): H da amostra +- TOLERANCIA_H; S e V minimos TOLERANCIA_SV abaixo da amostra.

"""

import cv2
import numpy as np

AREA_MINIMA = 500
TOLERANCIA_H = 10
TOLERANCIA_SV = 60


def suavizar(imagem):
    return cv2.GaussianBlur(imagem, (7, 7), 0)


def para_hsv(imagem):
    return cv2.cvtColor(imagem, cv2.COLOR_BGR2HSV)


def mascara(hsv, inferior, superior):
    def faixa(inf, sup):
        return cv2.inRange(hsv, np.array(inf, np.uint8), np.array(sup, np.uint8))
    if inferior[0] <= superior[0]:
        return faixa(inferior, superior)
    return faixa(inferior, (179, *superior[1:])) | faixa((0, *inferior[1:]), superior)


def morfologia(mascara_binaria):
    nucleo = np.ones((5, 5), np.uint8)
    aberta = cv2.morphologyEx(mascara_binaria, cv2.MORPH_OPEN, nucleo)
    return cv2.morphologyEx(aberta, cv2.MORPH_CLOSE, nucleo)


def maior_contorno(mascara_binaria):
    contornos, _ = cv2.findContours(mascara_binaria, cv2.RETR_EXTERNAL,
                                    cv2.CHAIN_APPROX_SIMPLE)
    maior = max(contornos, key=cv2.contourArea, default=None)
    if maior is None or cv2.contourArea(maior) < AREA_MINIMA:
        return None
    return maior


def centro(contorno):
    if contorno is None:
        return None
    m = cv2.moments(contorno)
    if m["m00"] == 0:
        return None
    return int(m["m10"] / m["m00"]), int(m["m01"] / m["m00"])


def limites_da_amostra(h, s, v):
    inferior = ((h - TOLERANCIA_H) % 180, max(s - TOLERANCIA_SV, 0), max(v - TOLERANCIA_SV, 0))
    superior = ((h + TOLERANCIA_H) % 180, 255, 255)
    return inferior, superior


def amostrar(quadro, x, y, raio=5):
    regiao = para_hsv(suavizar(quadro))[max(y - raio, 0):y + raio + 1, max(x - raio, 0):x + raio + 1]
    return tuple(int(v) for v in np.median(regiao.reshape(-1, 3), axis=0))


def processar(quadro, inferior, superior):
    suavizado = suavizar(quadro)
    hsv = para_hsv(suavizado)
    binaria = mascara(hsv, inferior, superior)
    limpa = morfologia(binaria)
    contorno = maior_contorno(limpa)
    return limpa, centro(contorno)
