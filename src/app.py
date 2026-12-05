"""Rastreamento de objeto colorido pela webcam. Uso: python src/app.py

- Clique no video: calibra a cor.
- Tecla s: salva imagem e mascara em resultados/.

"""

import os
import time
from tkinter import messagebox

import cv2

from captura import ler_quadro, listar_cameras
from interface import JanelaConfiguracao
from processamento import amostrar, processar

JANELA = "Rastreamento"
RESULTADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resultados")


def marcar(quadro, ponto):
    if ponto is None:
        cv2.putText(quadro, "Objeto perdido", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    else:
        cv2.circle(quadro, ponto, 8, (0, 0, 255), -1)
    return quadro


def salvar(tela, mascara):
    os.makedirs(RESULTADOS, exist_ok=True)
    nome = time.strftime("%Y%m%d_%H%M%S")
    cv2.imwrite(os.path.join(RESULTADOS, f"{nome}_imagem.png"), tela)
    cv2.imwrite(os.path.join(RESULTADOS, f"{nome}_mascara.png"), mascara)
    return nome


def rastrear(config):
    camera = cv2.VideoCapture(int(config.camera.get()))
    if not camera.isOpened():
        messagebox.showerror("Erro", "Não foi possível abrir a câmera.")
        return
    config.botao["state"] = "disabled"
    ultimo_quadro = None

    def ao_clicar(evento, x, y, _flags, _param):
        if evento == cv2.EVENT_LBUTTONDOWN and ultimo_quadro is not None:
            config.usar_amostra(*amostrar(ultimo_quadro, x, y))

    cv2.namedWindow(JANELA)
    cv2.setMouseCallback(JANELA, ao_clicar)

    def encerrar():
        camera.release()
        cv2.destroyAllWindows()
        config.botao["state"] = "normal"

    def passo():
        nonlocal ultimo_quadro
        inferior, superior = config.limites()
        quadro = ler_quadro(camera)
        if quadro is None:
            messagebox.showerror("Erro", "A câmera parou de enviar imagens.")
            return encerrar()
        ultimo_quadro = quadro.copy()

        mascara, ponto = processar(quadro, inferior, superior)
        cv2.imshow(JANELA, marcar(quadro, ponto))
        cv2.imshow("Mascara", mascara)

        tecla = cv2.waitKey(1) & 0xFF
        if cv2.getWindowProperty(JANELA, cv2.WND_PROP_VISIBLE) < 1:
            return encerrar()
        if tecla == ord("s"):
            config.status["text"] = f"Salvo em resultados/: {salvar(quadro, mascara)}"
        config.after(1, passo)

    passo()


def main():
    cameras = listar_cameras()
    if not cameras:
        messagebox.showerror("Erro", "Nenhuma câmera encontrada. Verifique se "
                             "ela está conectada e se não está em uso.")
        return
    JanelaConfiguracao(cameras, rastrear).mainloop()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
