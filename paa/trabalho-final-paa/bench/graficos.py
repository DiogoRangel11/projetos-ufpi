#!/usr/bin/env python3
"""Gera as figuras do relatorio (PDF vetorial) a partir de ../resultados/*.json.
Uso (a partir de bench/):  python3 -I graficos.py
Requer matplotlib e numpy.
"""
import json, math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(os.path.dirname(AQUI), "resultados")
FIG = os.path.join(os.path.dirname(AQUI), "relatorio", "figs")
os.makedirs(FIG, exist_ok=True)

# Paleta categorica (ordem fixa) e tintas neutras
S1, S2, S3, S4, S5 = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
S6, S7 = "#008a17", "#6a4ce2"
TINTA, TINTA2, GRADE, EIXO = "#191919", "#666666", "#e7e7e7", "#c2c2c2"

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Nimbus Roman", "DejaVu Serif"],
    "font.size": 9, "axes.edgecolor": EIXO, "axes.labelcolor": TINTA2,
    "xtick.color": TINTA2, "ytick.color": TINTA2, "axes.grid": True,
    "grid.color": GRADE, "grid.linewidth": 0.6, "axes.spines.top": False,
    "axes.spines.right": False, "legend.frameon": False, "lines.linewidth": 2,
    "lines.markersize": 5, "figure.dpi": 150,
})


def carrega(nome):
    with open(os.path.join(RES, nome + ".json")) as f:
        return json.load(f)


def fecha(fig, nome):
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, nome + ".pdf"))
    fig.savefig(os.path.join(FIG, nome + ".png"), dpi=130)
    plt.close(fig)


def fig1088():
    d = carrega("e1088")
    ale = [x for x in d if x["tipo"] == "aleatoria"]
    esc = [x for x in d if x["tipo"] == "escala_dc"]
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    n = [x["n"] for x in ale if x["fb"]["t"] is not None]
    t = [x["fb"]["t"] * 1e3 for x in ale if x["fb"]["t"] is not None]
    ax.plot(n, t, "o-", color=S2, label="Força bruta (Bubble Sort)")
    n2 = [x["n"] for x in ale + esc]
    t2 = [x["dc"]["t"] * 1e3 for x in ale + esc]
    ax.plot(n2, t2, "s-", color=S1, label="Divisão e conquista (Merge Sort)")
    ax.axhline(3000, color=TINTA2, lw=1, ls="--")
    ax.text(1.5e5, 3700, "limite de tempo (3 s)", color=TINTA2, fontsize=8)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("Tamanho da permutação N"); ax.set_ylabel("Tempo (ms, escala log)")
    ax.legend(loc="upper left")
    fecha(fig, "fig_1088")


def fig2095():
    d = carrega("e2095")
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    br = [(x["n"], x["bruta"]["t"] * 1e3) for x in d if x["bruta"] and x["bruta"]["t"]]
    qd = [(x["n"], x["quad"]["t"] * 1e3) for x in d if x["quad"] and x["quad"]["t"] and x["n"] >= 1000]
    gu = [(x["n"], x["gulosa"]["t"] * 1e3) for x in d if x["n"] >= 4]
    ax.plot(*zip(*br), "o-", color=S2, label="Permutações  O(N!·N)")
    ax.plot(*zip(*qd), "^-", color=S3, label="Pareamento linear  O(N²)")
    ax.plot(*zip(*gu), "s-", color=S1, label="Guloso com ordenação  O(N log N)")
    ax.axhline(1000, color=TINTA2, lw=1, ls="--")
    ax.text(150, 1300, "limite de tempo (1 s)", color=TINTA2, fontsize=8)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("Número de soldados N (escala log)"); ax.set_ylabel("Tempo (ms, escala log)")
    ax.legend(loc="upper right", fontsize=7.5)
    fecha(fig, "fig_2095")


def fig1034pd():
    d = carrega("e1034dp")["porM"]
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    k = [x["k"] for x in d]
    ax.plot(k, [x["pd"]["t"] * 1e3 for x in d], "s-", color=S1, label=r"PD bottom-up  $\Theta(N M) = \Theta(N\,2^k)$")
    ax.plot(k, [x["gu"]["t"] * 1e3 for x in d], "o-", color=S2, label=r"Heurística gulosa  $O(N \log N)$")
    ax.set_yscale("log")
    ax.set_xlabel(r"$k$ = número de bits de $M$  ($M = 2^k$)")
    ax.set_xticks(range(10, 28, 2))
    ax.set_ylabel("Tempo (ms, escala log)")
    ax.legend(loc="upper left", fontsize=8)
    fecha(fig, "fig_1034_bits")


def fig1034ing():
    d = carrega("e1034ing")
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    cores = [S1, S2, S3, S4, S7]
    marc = ["o", "x", "s", "^", "D"]
    for cor, mk, (nome, v) in zip(cores, marc, d.items()):
        pts = [p for p in v["pontos"] if p["ing"]["t"] is not None]
        if not pts:
            continue
        m = [p["m"] for p in pts]
        t = [p["ing"]["t"] * 1e3 for p in pts]
        rot = "{" + ",".join(map(str, v["blocos"])) + "}" + f"  (ρ≈{v['r']:.3f})"
        ax.plot(m, t, "-", marker=mk, color=cor, label=rot, mew=1.5)
    ax.axhline(3000, color=TINTA2, lw=1, ls="--")
    ax.set_yscale("log")
    ax.set_xlabel("Comprimento alvo M"); ax.set_ylabel("Tempo (ms, escala log)")
    ax.text(55, 3700, "3 s", color=TINTA2, fontsize=8)
    ax.legend(loc="upper left", fontsize=7)
    fecha(fig, "fig_1034_ingenuo")


def fig1034gap():
    d = carrega("e1034gap")
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    n = [str(x["n"]) for x in d["porN"]]
    frac = [100 * x["subotimas"] / x["qtd"] for x in d["porN"]]
    barras = ax.bar(n, frac, color=S1, width=0.6)
    for b, f in zip(barras, frac):
        ax.text(b.get_x() + b.get_width() / 2, f + 1, f"{f:.1f}%".replace(".", ","), ha="center", fontsize=8, color=TINTA)
    ax.set_xlabel("Número de tipos de blocos N")
    ax.set_ylabel("Instâncias com resposta subótima (%)")
    ax.set_ylim(0, max(frac) * 1.18 + 1)
    ax.grid(axis="x", visible=False)
    fecha(fig, "fig_1034_gap")


def exporta_csv():
    """Exporta os dados das figuras em CSV (usados por graficos.gp)."""
    pasta = os.path.join(RES, "csv")
    os.makedirs(pasta, exist_ok=True)
    seg = lambda r: "" if r is None or r["t"] is None else f"{r['t'] * 1e3:.4f}"
    with open(os.path.join(pasta, "1088.csv"), "w") as f:
        f.write("n,forcabruta_ms,dc_ms\n")
        for x in carrega("e1088"):
            if x["tipo"] in ("aleatoria", "escala_dc"):
                f.write(f"{x['n']},{seg(x['fb'])},{seg(x['dc'])}\n")
    with open(os.path.join(pasta, "2095.csv"), "w") as f:
        f.write("n,permutacoes_ms,quadratica_ms,gulosa_ms\n")
        for x in carrega("e2095"):
            f.write(f"{x['n']},{seg(x['bruta'])},{seg(x['quad'])},{seg(x['gulosa'])}\n")
    with open(os.path.join(pasta, "1034_bits.csv"), "w") as f:
        f.write("k,m,pd_ms,guloso_ms\n")
        for x in carrega("e1034dp")["porM"]:
            f.write(f"{x['k']},{x['m']},{seg(x['pd'])},{seg(x['gu'])}\n")
    for nome, v in carrega("e1034ing").items():
        with open(os.path.join(pasta, f"1034_ing_{nome}.csv"), "w") as f:
            f.write("m,chamadas,ingenua_ms\n")
            for p in v["pontos"]:
                f.write(f"{p['m']},{p['chamadas']},{seg(p['ing'])}\n")


if __name__ == "__main__":
    exporta_csv()
    for f in (fig1088, fig2095, fig1034pd, fig1034ing, fig1034gap):
        try:
            f()
            print("ok", f.__name__)
        except FileNotFoundError as e:
            print("faltando", e)
