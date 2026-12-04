#!/usr/bin/env python3
"""Experimentos do Trabalho Final de PAA (todas as medicoes sobre binarios C++ -O2).

Uso (a partir de bench/):  python3 -I experimentos.py EXPERIMENTO
EXPERIMENTO in {e1088, e2095, e1034dp, e1034ing, e1034gap, e1034tab, e_extra, todos}
Resultados sao gravados em ../resultados/<experimento>.json
"""
import json, math, os, random, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from runner import mede  # noqa: E402

RAIZ = os.path.dirname(AQUI)
BIN = os.path.join(RAIZ, "bin")
INST = os.path.join(RAIZ, "instancias", "sinteticas")
RES = os.path.join(RAIZ, "resultados")
GER = os.path.join(RAIZ, "geradores")
os.makedirs(INST, exist_ok=True)
os.makedirs(RES, exist_ok=True)


def gera(script, args, nome):
    caminho = os.path.join(INST, nome)
    if not os.path.exists(caminho):
        with open(caminho, "w") as f:
            subprocess.run([sys.executable, "-I", os.path.join(GER, script)] +
                           [str(a) for a in args], stdout=f, check=True)
    return caminho


def salva(nome, dados):
    with open(os.path.join(RES, nome + ".json"), "w") as f:
        json.dump(dados, f, indent=1)
    print(f"[ok] {nome} salvo", flush=True)


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- 1088
def e1088():
    linhas = []
    for n in [1000, 2000, 5000, 10000, 20000, 50000, 100000]:
        arq = gera("gen_1088.py", [n, 1, "aleatoria", n], f"1088_ale_{n}.in")
        fb = mede(f"{BIN}/1088_forcabruta", arq, reps=3 if n <= 20000 else 1, timeout=120)
        dc = mede(f"{BIN}/1088_divisaoeconquista", arq, reps=5)
        assert fb["saida"] is None or fb["saida"] == dc["saida"]
        linhas.append({"n": n, "tipo": "aleatoria", "fb": fb, "dc": dc})
        log("1088", n, fb["t"], dc["t"])
    for tipo in ["ordenada", "quase", "invertida"]:
        n = 100000
        arq = gera("gen_1088.py", [n, 1, tipo, 7], f"1088_{tipo}_{n}.in")
        fb = mede(f"{BIN}/1088_forcabruta", arq, reps=1, timeout=120)
        dc = mede(f"{BIN}/1088_divisaoeconquista", arq, reps=5)
        linhas.append({"n": n, "tipo": tipo, "fb": fb, "dc": dc})
        log("1088", tipo, fb["t"], dc["t"])
    # estresse no formato do juiz: 20 casos com N = 10^5 no mesmo arquivo
    arq = gera("gen_1088.py", [100000, 20, "aleatoria", 99], "1088_estresse_20x1e5.in")
    fb = mede(f"{BIN}/1088_forcabruta", arq, reps=1, timeout=60)
    dc = mede(f"{BIN}/1088_divisaoeconquista", arq, reps=5)
    linhas.append({"n": 100000, "tipo": "estresse20", "fb": fb, "dc": dc})
    # escalabilidade da D&C alem do limite do problema
    for n in [200000, 500000, 1000000, 2000000, 5000000]:
        arq = gera("gen_1088.py", [n, 1, "aleatoria", n], f"1088_ale_{n}.in")
        dc = mede(f"{BIN}/1088_divisaoeconquista", arq, reps=5)
        linhas.append({"n": n, "tipo": "escala_dc", "fb": None, "dc": dc})
        log("1088 dc", n, dc["t"])
    salva("e1088", linhas)


# ---------------------------------------------------------------- 2095
def e2095():
    linhas = []
    for n in range(4, 14):
        arq = gera("gen_2095.py", [n, 1000 + n], f"2095_{n}.in")
        br = mede(f"{BIN}/2095_bruta", arq, reps=3 if n <= 11 else 1, timeout=150)
        gu = mede(f"{BIN}/2095_gulosa", arq, reps=5)
        qd = mede(f"{BIN}/2095_quadratica", arq, reps=5)
        assert br["saida"] is None or br["saida"] == gu["saida"] == qd["saida"]
        linhas.append({"n": n, "bruta": br, "quad": qd, "gulosa": gu})
        log("2095", n, br["t"], gu["t"], gu["saida"])
    for n in [1000, 3000, 10000, 30000, 100000]:
        arq = gera("gen_2095.py", [n, 2000 + n], f"2095_{n}.in")
        qd = mede(f"{BIN}/2095_quadratica", arq, reps=3 if n <= 30000 else 1, timeout=120)
        gu = mede(f"{BIN}/2095_gulosa", arq, reps=5)
        assert qd["saida"] is None or qd["saida"] == gu["saida"]
        linhas.append({"n": n, "bruta": None, "quad": qd, "gulosa": gu})
        log("2095", n, qd["t"], gu["t"])
    for n in [300000, 1000000, 3000000]:
        arq = gera("gen_2095.py", [n, 3000 + n], f"2095_{n}.in")
        gu = mede(f"{BIN}/2095_gulosa", arq, reps=5)
        linhas.append({"n": n, "bruta": None, "quad": None, "gulosa": gu})
        log("2095 gu", n, gu["t"])
    salva("e2095", linhas)


# ---------------------------------------------------------------- 1034
def chamadas_exatas(blocos, m):
    """Numero exato de chamadas de calculaMinimoExponencial(blocos, m):
    C(r) = 1 se r <= 0;  C(r) = 1 + soma_b C(r - b) se r > 0."""
    C = [1] * (m + 1)
    for r in range(1, m + 1):
        C[r] = 1 + sum(C[r - b] if r - b >= 0 else 1 for b in blocos)
    return C[m]


def raiz_caracteristica(blocos):
    """Unica raiz real positiva > 1 de  sum_b x^(-b) = 1  (bissecao)."""
    if len(blocos) == 1:
        return 1.0
    lo, hi = 1.0 + 1e-12, float(len(blocos)) + 1
    for _ in range(200):
        mid = (lo + hi) / 2
        if sum(mid ** (-b) for b in blocos) > 1:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def log10_chamadas(blocos, m):
    """log10 do numero de chamadas, exato para m pequeno, assintotico p/ m grande."""
    if m <= 3000:
        return math.log10(chamadas_exatas(blocos, m))
    r = raiz_caracteristica(blocos)
    base = 3000
    return math.log10(chamadas_exatas(blocos, base)) + (m - base) * math.log10(r)


def escreve_1034(nome, instancias):
    caminho = os.path.join(INST, nome)
    with open(caminho, "w") as f:
        f.write(f"{len(instancias)}\n")
        for blocos, m in instancias:
            f.write(f"{len(blocos)} {m}\n{' '.join(map(str, blocos))}\n")
    return caminho


def e1034dp():
    """Tempo da PD e do guloso em funcao de M (potencias de 2) e de N."""
    rng = random.Random(1034)
    blocos25 = [1] + rng.sample(range(2, 101), 24)
    porM = []
    for k in range(10, 28):
        m = 2 ** k
        arq = escreve_1034(f"1034_pd_k{k}.in", [(blocos25, m)])
        pd = mede(f"{BIN}/1034_PD", arq, reps=3 if k <= 25 else 1, timeout=120)
        gu = mede(f"{BIN}/1034_Guloso", arq, reps=5)
        porM.append({"k": k, "m": m, "pd": pd, "gu": gu})
        log("1034 pd", k, pd["t"], pd["mem"], gu["t"])
    porN = []
    for n in [2, 5, 10, 15, 20, 25]:
        b = [1] + rng.sample(range(2, 101), n - 1)
        arq = escreve_1034(f"1034_pd_n{n}.in", [(b, 10 ** 6)])
        pd = mede(f"{BIN}/1034_PD", arq, reps=5)
        gu = mede(f"{BIN}/1034_Guloso", arq, reps=5)
        porN.append({"n": n, "m": 10 ** 6, "pd": pd, "gu": gu})
        log("1034 porN", n, pd["t"])
    salva("e1034dp", {"blocos25": blocos25, "porM": porM, "porN": porN})


CONJ_ING = {
    "A1": [1, 2],
    "A2": [1, 3, 4],
    "A3": [1, 2, 3],
    "A4": [1, 5],
    "A5": [1, 5, 10, 15, 25, 50],
}


def e1034ing():
    """Crescimento exponencial da recursao ingenua (arquivo original 1034_Guloso.cpp)."""
    saida = {}
    for nome, blocos in CONJ_ING.items():
        r = raiz_caracteristica(blocos)
        pts = []
        # escolhe M de modo que C(M) cubra ~10^3 ... ~10^10.5 chamadas
        m = 1
        alvo = 3.0
        while alvo <= 10.6:
            while math.log10(chamadas_exatas(blocos, m)) < alvo:
                m += 1
            arq = escreve_1034(f"1034_ing_{nome}_{m}.in", [(blocos, m)])
            res = mede(f"{BIN}/1034_Ingenuo", arq, reps=3, timeout=40)
            pd = mede(f"{BIN}/1034_PD", arq, reps=3)
            c = chamadas_exatas(blocos, m)
            if res["saida"] is not None:
                assert res["saida"] == pd["saida"]
            pts.append({"m": m, "chamadas": c, "ing": res, "pd": pd})
            log("1034 ing", nome, m, c, res["t"])
            if res["t"] is None:
                break
            alvo += 0.75
        saida[nome] = {"blocos": blocos, "r": r, "pontos": pts}
    salva("e1034ing", saida)


def e1034gap():
    """Qualidade da heuristica gulosa frente ao otimo (PD)."""
    rng = random.Random(4301)
    out = {}
    # (a) por numero de tipos de blocos N, M uniforme em [1, 10^4]
    porN = []
    for n in [2, 3, 5, 10, 15, 20, 25]:
        inst = []
        for _ in range(1000):
            b = [1] + rng.sample(range(2, 101), n - 1)
            inst.append((b, rng.randint(1, 10 ** 4)))
        arq = escreve_1034(f"1034_gap_n{n}.in", inst)
        pd = mede(f"{BIN}/1034_PD", arq, reps=1, timeout=300)["saida"]
        gu = mede(f"{BIN}/1034_Guloso", arq, reps=1)["saida"]
        razoes = [int(g) / int(p) for g, p in zip(gu, pd)]
        dif = [int(g) - int(p) for g, p in zip(gu, pd)]
        porN.append({"n": n, "qtd": len(inst),
                     "subotimas": sum(1 for x in dif if x > 0),
                     "razao_media": sum(razoes) / len(razoes),
                     "razao_max": max(razoes),
                     "dif_media": sum(dif) / len(dif),
                     "dif_max": max(dif)})
        log("gap N", porN[-1])
    out["porN"] = porN
    # (b) instancias grandes, N uniforme em [2,25], M uniforme em [1, 10^6]
    inst = []
    for _ in range(300):
        n = rng.randint(2, 25)
        inst.append(([1] + rng.sample(range(2, 101), n - 1), rng.randint(1, 10 ** 6)))
    arq = escreve_1034("1034_gap_grandes.in", inst)
    pd = [int(x) for x in mede(f"{BIN}/1034_PD", arq, reps=1, timeout=600)["saida"]]
    gu = [int(x) for x in mede(f"{BIN}/1034_Guloso", arq, reps=1)["saida"]]
    razoes = [g / p for g, p in zip(gu, pd)]
    out["grandes"] = {"qtd": len(inst), "subotimas": sum(g > p for g, p in zip(gu, pd)),
                      "razao_media": sum(razoes) / len(razoes), "razao_max": max(razoes),
                      "histograma": razoes}
    # (c) familia de pior caso {1, c, c+1} com M = 2c: guloso = c, otimo = 2
    fam = []
    for c in [3, 5, 10, 20, 50, 99]:
        arq = escreve_1034(f"1034_pior_{c}.in", [([1, c, c + 1], 2 * c)])
        pd = int(mede(f"{BIN}/1034_PD", arq, reps=1)["saida"][0])
        gu = int(mede(f"{BIN}/1034_Guloso", arq, reps=1)["saida"][0])
        fam.append({"c": c, "m": 2 * c, "pd": pd, "gu": gu})
    out["pior_caso"] = fam
    salva("e1034gap", out)


def e1034tab():
    """Tabela comparativa das tres abordagens em instancias nomeadas."""
    rng = random.Random(77)
    nomeadas = [
        ("Beecrowd-ex1", [1, 5, 10, 15, 25, 50], 100),
        ("Beecrowd-ex2", [1, 5], 103),
        ("Contraex-1", [1, 3, 4], 6),
        ("Contraex-2", [1, 7, 10], 14),
        ("Contraex-3", [1, 99, 100], 198),
        ("Sint-P1", [1] + rng.sample(range(2, 21), 4), 30),
        ("Sint-P2", [1] + rng.sample(range(2, 21), 7), 45),
        ("Sint-P3", [1] + rng.sample(range(2, 31), 9), 60),
        ("Sint-M1", [1] + rng.sample(range(2, 101), 24), 10 ** 3),
        ("Sint-M2", [1] + rng.sample(range(2, 101), 24), 10 ** 4),
        ("Sint-G1", [1] + rng.sample(range(2, 101), 24), 10 ** 5),
        ("Sint-G2", [1] + rng.sample(range(2, 101), 24), 10 ** 6),
        ("Sint-X1", [1] + rng.sample(range(2, 101), 24), 10 ** 7),
        ("Sint-X2", [1] + rng.sample(range(2, 101), 24), 5 * 10 ** 7),
    ]
    linhas = []
    for nome, blocos, m in nomeadas:
        arq = escreve_1034(f"1034_tab_{nome}.in", [(blocos, m)])
        ing = mede(f"{BIN}/1034_Ingenuo", arq, reps=3, timeout=30)
        gu = mede(f"{BIN}/1034_Guloso", arq, reps=5)
        pd = mede(f"{BIN}/1034_PD", arq, reps=3, timeout=120)
        linhas.append({"nome": nome, "blocos": blocos, "n": len(blocos), "m": m,
                       "log10_chamadas": log10_chamadas(blocos, m) if m <= 10 ** 5 else
                       log10_chamadas(blocos, 3000) + (m - 3000) * math.log10(raiz_caracteristica(blocos)),
                       "ing": ing, "gu": gu, "pd": pd})
        log("tab", nome, ing["t"], ing["saida"], gu["saida"], pd["saida"], pd["t"])
    salva("e1034tab", linhas)


def reducao_subset_sum(s, t):
    """Reducao SUBSET-SUM -> MIN-BLOCOS-DEC (secao 3.3 do relatorio).
    Retorna (blocos, M, K)."""
    n = len(s)
    B = n * max(s) + 1                      # base sem "vai-um"
    blocos = [1]
    for i, si in enumerate(s, start=1):
        blocos += [B ** i, B ** i + si]     # q_i (nao escolhe) e p_i (escolhe)
    M = sum(B ** i for i in range(1, n + 1)) + t
    return blocos, M, n


def e_extra():
    out = {"1088": [], "1034": [], "reducao": []}
    for n, arq in [(100000, "1088_ale_100000.in"), (1000000, "1088_ale_1000000.in"),
                   (5000000, "1088_ale_5000000.in"), ("20x1e5", "1088_estresse_20x1e5.in")]:
        caminho = os.path.join(INST, arq)
        dc = mede(f"{BIN}/1088_divisaoeconquista", caminho, reps=5)
        cc = mede(f"{BIN}/1088_ciclos", caminho, reps=5)
        assert dc["saida"] == cc["saida"]
        out["1088"].append({"n": n, "dc": dc, "ciclos": cc})
        log("extra 1088", n, dc["t"], cc["t"])
    b25 = json.load(open(os.path.join(RES, "e1034dp.json")))["blocos25"]
    for m in [2 ** 20, 2 ** 24, 2 ** 27, 10 ** 9, 10 ** 12, 10 ** 18]:
        arq = escreve_1034(f"1034_lim_{m}.in", [(b25, m)])
        lim = mede(f"{BIN}/1034_PDLimitada", arq, reps=5)
        pd = mede(f"{BIN}/1034_PD", arq, reps=1, timeout=60) if m <= 2 ** 27 else None
        gu = mede(f"{BIN}/1034_Guloso", arq, reps=5)
        if pd:
            assert pd["saida"] == lim["saida"]
        out["1034"].append({"m": m, "lim": lim, "pd": pd, "gu": gu})
        log("extra 1034", m, lim["t"], lim["saida"], pd and pd["t"])
    for s_, t_ in [([3, 5, 7], 10), ([3, 5, 7], 4), ([3, 5, 7], 15), ([2, 9, 4, 11], 17),
                   ([2, 9, 4, 11], 14)]:
        blocos, M, K = reducao_subset_sum(s_, t_)
        arq = escreve_1034(f"1034_red_{'_'.join(map(str, s_))}_{t_}.in", [(blocos, M)])
        pd = mede(f"{BIN}/1034_PD", arq, reps=3)
        ss = any(sum(c for c, bit in zip(s_, range(len(s_))) if (mask >> bit) & 1) == t_
                 for mask in range(1 << len(s_)))
        out["reducao"].append({"s": s_, "t": t_, "blocos": blocos, "M": M, "K": K,
                               "opt": int(pd["saida"][0]), "subset_sum": ss})
        log("reducao", s_, t_, M, pd["saida"], ss)
    salva("e_extra", out)


if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "todos"
    fns = {"e1088": e1088, "e2095": e2095, "e1034dp": e1034dp,
           "e1034ing": e1034ing, "e1034gap": e1034gap, "e1034tab": e1034tab,
           "e_extra": e_extra}
    for nome, fn in fns.items():
        if alvo in (nome, "todos"):
            fn()
