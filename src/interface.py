"""Janela de configuracao: camera e limites HSV.

- usar_amostra(): calibra as barras pelo HSV clicado.

"""

import colorsys
import tkinter as tk
from tkinter import ttk

from processamento import limites_da_amostra

AMOSTRA_INICIAL = (60, 160, 130)


class JanelaConfiguracao(tk.Tk):
    def __init__(self, cameras, ao_iniciar):
        super().__init__()
        self.title("chroma-tracking")
        self.minsize(360, 0)

        ttk.Label(self, text="Câmera").pack(anchor="w", padx=10)
        self.camera = ttk.Combobox(self, values=cameras, state="readonly")
        self.camera.current(0)
        self.camera.pack(fill="x", padx=10, pady=(0, 8))

        self.h_min = self.barra("H mín", 179, com_amostra=True)
        self.h_max = self.barra("H máx", 179, com_amostra=True)
        self.s_min = self.barra("S mín", 255)
        self.v_min = self.barra("V mín", 255)
        self.usar_amostra(*AMOSTRA_INICIAL)

        self.botao = ttk.Button(self, text="Iniciar", command=lambda: ao_iniciar(self))
        self.botao.pack(fill="x", padx=10, pady=8)
        self.status = ttk.Label(self, justify="center",
                                text="Clique no objeto no vídeo para calibrar\ns: salvar")
        self.status.pack(padx=10, pady=(0, 8))

    def barra(self, rotulo, maximo, com_amostra=False):
        linha = ttk.Frame(self)
        linha.pack(fill="x", padx=10)
        escala = tk.Scale(linha, label=rotulo, to=maximo, orient="horizontal")
        escala.pack(side="left", fill="x", expand=True)
        if com_amostra:
            amostra = tk.Frame(linha, width=24, height=24, relief="solid", bd=1)
            amostra.pack(side="left", anchor="s", padx=(8, 0), pady=(0, 4))
            escala["command"] = lambda h: amostra.config(bg=cor_do_matiz(int(h)))
        return escala

    def usar_amostra(self, h, s, v):
        (h_min, s_min, v_min), (h_max, _, _) = limites_da_amostra(h, s, v)
        self.h_min.set(h_min)
        self.h_max.set(h_max)
        self.s_min.set(s_min)
        self.v_min.set(v_min)

    def limites(self):
        return ((self.h_min.get(), self.s_min.get(), self.v_min.get()),
                (self.h_max.get(), 255, 255))


def cor_do_matiz(h):
    rgb = colorsys.hsv_to_rgb(h / 180, 1, 1)
    return "#%02x%02x%02x" % tuple(int(c * 255) for c in rgb)
