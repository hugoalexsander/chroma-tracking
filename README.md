# chroma-tracking

Trabalho final de Visão Computacional.

## Alunos

DANIEL NOLETO DE OLIVEIRA - 202200501 \
HUGO ALEX SANDER OLIVEIRA ARAUJO - 202206971

## Objetivo

Rastrear pela webcam, em tempo real, um objeto de cor forte, usando segmentação por cor e técnicas clássicas de Visão Computacional.

## Requisitos

- Python 3.8 ou superior (com Tkinter)
- Bibliotecas: 
  - **OpenCV**
  - **NumPy**

## Algoritmo

Cada quadro é espelhado na captura e passa por `processar()`:

1. Filtro Gaussiano (7×7) contra ruído
2. Conversão para HSV, que separa a cor (H) do brilho (V)
3. Máscara binária por faixa de cor (`inRange`)
4. Abertura e fechamento morfológicos (5×5)
5. Maior contorno, ignorando áreas menores que 500 px
6. Centro pelos momentos: (m10/m00, m01/m00)

## Instalação e execução

```bash
pip install -r requirements.txt
python src/app.py
```

| Ação | Efeito |
|---|---|
| clique no vídeo | calibra a cor pelo objeto clicado |
| `s` | salva a imagem e a máscara em `resultados/` |
| fechar a janela do vídeo | para o rastreamento |

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `src/app.py` | laço principal: captura, processa, mostra e trata as teclas |
| `src/interface.py` | janela de configuração |
| `src/captura.py` | busca de câmeras e leitura do quadro |
| `src/processamento.py` | etapas do processamento |
| `src/teste.py` | testes com os vídeos de `dados/` |
| `dados/` | vídeo original e vídeos de teste |
| `resultados/` | imagens salvas pela aplicação |
| `apresentacao/` | arquivo do vídeo |

## Limitações

- Segue só o maior objeto da cor; outro objeto igual e maior atrapalha.
- Pouca luz e luz colorida alteram S, V e H.
- Movimento rápido borra a cor; oclusão parcial desloca o centro.

## Testes

```bash
python src/teste.py
```

| Cenário | Resultado |
|---|---|
| Boa luz (vídeo original) | Encontrada o tempo todo. |
| Pouca luz | Perdida quando escurece demais; volta com a luz. |
| Movimento rápido | Centro atrasado; perdida no borrão mais forte. |
| Objeto da mesma cor | Pula para o círculo quando ele é maior que a bola. |
| Objeto parcialmente oculto | Perdida quando as barras a dividem em pedaços pequenos. |

### Fonte do vídeo

[https://commons.wikimedia.org/wiki/File:Blocked-pendulum-slow-motion.webm](https://commons.wikimedia.org/wiki/File:Blocked-pendulum-slow-motion.webm)
