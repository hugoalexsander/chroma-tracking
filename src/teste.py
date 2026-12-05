"""
Testes do rastreador

"""

import os
import tkinter as tk
from tkinter import ttk

import cv2
import numpy as np

from app import marcar
from processamento import limites_da_amostra, processar

DADOS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados"))
AMOSTRA = (29, 160, 213)
LIMITES = limites_da_amostra(*AMOSTRA)
JANELA = "Teste"
TESTES = {"Pouca luz": "pouca_luz", "Movimento rápido": "movimento_rapido",
          "Objeto da mesma cor": "mesma_cor", "Objeto parcialmente oculto": "parcialmente_oculto"}


def rodar(janela, condicao):
    janela.withdraw()
    videos = [cv2.VideoCapture(os.path.join(DADOS, nome + ".mp4")) for nome in ("pendulo", condicao)]
    while True:
        lidos = [video.read() for video in videos]
        if not all(ok for ok, _ in lidos):
            break
        linhas = []
        for (_, imagem), titulo in zip(lidos, ("original", condicao)):
            ponto = processar(imagem, *LIMITES)[1]
            cv2.putText(imagem, titulo, (10, 350), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            linhas.append(np.hstack([imagem, marcar(imagem.copy(), ponto)]))
        cv2.imshow(JANELA, np.vstack(linhas))
        cv2.waitKey(1)
        if cv2.getWindowProperty(JANELA, cv2.WND_PROP_VISIBLE) < 1:
            break
    for video in videos:
        video.release()
    cv2.destroyAllWindows()
    janela.deiconify()


def main():
    janela = tk.Tk()
    janela.title("Testes")
    janela.minsize(280, 0)
    ttk.Label(janela, text="Escolha o teste:").pack(padx=10, pady=(10, 4))
    for nome, condicao in TESTES.items():
        ttk.Button(janela, text=nome, command=lambda c=condicao: rodar(janela, c)).pack(fill="x", padx=10, pady=2)
    ttk.Frame(janela, height=8).pack()
    janela.mainloop()


if __name__ == "__main__":
    main()
