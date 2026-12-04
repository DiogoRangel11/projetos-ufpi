#!/usr/bin/env python3
"""Gera as tabelas LaTeX do relatorio diretamente a partir de ../resultados/*.json,
garantindo que todo numero do texto venha das medicoes.
Uso (a partir de bench/):  python3 -I gera_tabelas.py
"""
import json, math, os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(os.path.dirname(AQUI), "resultados")
TAB = os.path.join(os.path.dirname(AQUI), "relatorio", "tabelas")
os.makedirs(TAB, exist_ok=True)


def J(nome):
    with open(os.path.join(RES, nome + ".json")) as f:
        return json.load(f)


def br(x, nd=2):
    """Numero com virgula decimal e separador de milhar fino."""
    s = f"{x:,.{nd}f}"
    return s.replace(",", "X").replace(".", "{,}").replace("X", "\\,")


def ms(r, limite=None):
    """Tempo em ms (dict de medicao)."""
    if r is None:
        return "--"
    if r["status"] == "TLE":
        return f"$>{limite}$\\,s" if limite else "TLE"
    if r["status"] == "RE":
        return "RE"
    t = r["t"] * 1e3
    if t < 10:
        return br(t, 2)
    if t < 1000:
        return br(t, 1)
    return br(t, 0)


def mb(r):
    return br(r["mem"] / 1024, 1) if r else "--"


def inteiro(n):
    return f"{n:,}".replace(",", "\\,")


def pot10(n):
    e = int(math.floor(math.log10(n)))
    m = n / 10 ** e
    if abs(m - 1) < 1e-9:
        return f"$10^{{{e}}}$"
    return f"${br(m, 1)}\\times10^{{{e}}}$" if m != int(m) else f"${int(m)}\\times10^{{{e}}}$"


def veredito(r, tl):
    if r is None:
        return "--"
    if r["status"] == "RE":
        return "RE"
    if r["status"] == "TLE" or r["t"] > tl:
        return "TLE"
    return "AC"


def ns_por_chamada():
    """Mediana do custo medido por chamada da recursao ingenua (pontos com t >= 0,1 s)."""
    v = sorted(p["ing"]["t"] / p["chamadas"] for c in J("e1034ing").values()
               for p in c["pontos"] if p["ing"]["status"] == "OK" and p["ing"]["t"] >= 0.1)
    return v[len(v) // 2]


def escreve(nome, texto):
    # limita cada tabela a largura do texto (pacote adjustbox)
    texto = re.sub(r"(\\begin\{tabular\}\{[^}]*\})", r"\\begin{adjustbox}{max width=\\textwidth}\n\1", texto)
    texto = texto.replace("\\end{tabular}", "\\end{tabular}\n\\end{adjustbox}")
    with open(os.path.join(TAB, nome + ".tex"), "w") as f:
        f.write(texto)


# ---------------------------------------------------------------- 1088
def t1088():
    d = J("e1088")
    ale = [x for x in d if x["tipo"] == "aleatoria"]
    L = []
    for x in ale:
        fb, dc = x["fb"], x["dc"]
        sp = br(fb["t"] / dc["t"], 1) + "$\\times$" if fb["t"] else "--"
        L.append(f"{inteiro(x['n'])} & {ms(fb, 120)} & {ms(dc)} & {sp} & {mb(fb)} & {mb(dc)} & "
                 f"{veredito(fb, 3)} / {veredito(dc, 3)} \\\\")
    escreve("t1088", r"""\begin{table}[H]
\centering
\caption{Problema 1088: força bruta (Bubble Sort) $\times$ divisão e conquista (Merge Sort) em permutações aleatórias com um caso por arquivo. Tempos em ms (mediana); memória = pico residente do processo; veredito esperado com TL = 3\,s.}
\label{tab:1088}
\small
\begin{tabular}{rrrrrrc}
\toprule
$N$ & Força bruta (ms) & D\&C (ms) & Speedup & Mem. FB (MB) & Mem. D\&C (MB) & Veredito FB / D\&C \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
""")
    # tipos de entrada + escala
    nomes = {"ordenada": "Ordenada (melhor caso)", "quase": "Quase ordenada (1\\% de trocas)",
             "aleatoria": "Aleatória (caso médio)", "invertida": "Invertida (pior caso)",
             "estresse20": "Arquivo com 20 casos aleatórios"}
    L = []
    for tipo in ["ordenada", "quase", "aleatoria", "invertida", "estresse20"]:
        x = [y for y in d if y["tipo"] == tipo and y["n"] == 100000][0]
        lim = 60 if tipo == "estresse20" else 120
        L.append(f"{nomes[tipo]} & {ms(x['fb'], lim)} & {ms(x['dc'])} & {veredito(x['fb'], 3)} / {veredito(x['dc'], 3)} \\\\")
    ex = J("e_extra")["1088"]
    L2 = []
    for x in ex:
        rot = "20 casos $\\times\\ 10^5$" if x["n"] == "20x1e5" else inteiro(x["n"])
        L2.append(f"{rot} & {ms(x['dc'])} & {ms(x['ciclos'])} & {mb(x['dc'])} & {mb(x['ciclos'])} \\\\")
    esc = [y for y in d if y["tipo"] == "escala_dc"]
    L3 = []
    base = [y for y in d if y["tipo"] == "aleatoria" and y["n"] == 100000][0]
    for y in [base] + esc:
        nlogn = y["n"] * math.log2(y["n"])
        L3.append(f"{inteiro(y['n'])} & {ms(y['dc'])} & {br(y['dc']['t'] * 1e9 / nlogn, 2)} & {mb(y['dc'])} \\\\")
    escreve("t1088b", r"""\begin{table}[H]
\centering
\caption{Problema 1088: sensibilidade ao tipo de entrada para $N = 10^5$. Tempos em ms; o arquivo de 20 casos usou limite local de 60\,s.}
\label{tab:1088tipos}
\small
\begin{tabular}{lrrc}
\toprule
Tipo de entrada & Força bruta (ms) & D\&C (ms) & Veredito FB / D\&C \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}

\begin{table}[H]
\centering
\caption{Problema 1088: escalabilidade da divisão e conquista além do limite do enunciado. A coluna ``ns$/(N\log_2 N)$'' deve ser aproximadamente constante se $T(N) = \Theta(N \log N)$.}
\label{tab:1088escala}
\small
\begin{tabular}{rrrr}
\toprule
$N$ & D\&C (ms) & ns$/(N\log_2 N)$ & Memória (MB) \\
\midrule
""" + "\n".join(L3) + r"""
\bottomrule
\end{tabular}
\end{table}

\begin{table}[H]
\centering
\caption{Problema 1088 (extensão): divisão e conquista $\Theta(N\log N)$ $\times$ paridade por contagem de ciclos $\Theta(N)$. Tempos em ms, incluindo a leitura da entrada.}
\label{tab:1088ciclos}
\small
\begin{tabular}{rrrrr}
\toprule
Entrada & D\&C (ms) & Ciclos (ms) & Mem. D\&C (MB) & Mem. ciclos (MB) \\
\midrule
""" + "\n".join(L2) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


# ---------------------------------------------------------------- 2095
def t2095():
    d = J("e2095")
    L = []
    for x in d:
        resp = x["gulosa"]["saida"][0]
        sp = ""
        L.append(f"{inteiro(x['n'])} & {ms(x['bruta'], 150) if x['bruta'] else 'não executado'} & "
                 f"{ms(x['quad'], 120) if x['quad'] else 'não executado'} & {ms(x['gulosa'])} & "
                 f"{inteiro(int(resp))} & {veredito(x['bruta'], 1) if x['bruta'] else 'TLE$^\\ast$'} / "
                 f"{veredito(x['quad'], 1) if x['quad'] else 'TLE$^\\ast$'} / {veredito(x['gulosa'], 1)} \\\\")
        if x["n"] == 13:
            L.append("\\midrule")
    escreve("t2095", r"""\begin{table}[H]
\centering
\caption{Problema 2095: tempo (ms) das três estratégias. Forças sorteadas uniformemente em $[1, 10^9]$ (sementes fixas). Veredito esperado com TL = 1\,s, na ordem permutações / $\Oh(S^2)$ / guloso. $^\ast$TLE inferido pela análise assintótica (execução inviável).}
\label{tab:2095}
\small
\begin{tabular}{rrrrrc}
\toprule
$S$ & Permutações & $\Oh(S^2)$ & Guloso & Resposta & Veredito \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


# ---------------------------------------------------------------- 1034
def t1034ing():
    d = J("e1034ing")
    L = []
    for nome, v in d.items():
        pts = v["pontos"]
        sel = pts[-5:]
        A = "\\{" + ",".join(map(str, v["blocos"])) + "\\}"
        for k, p in enumerate(sel):
            c = p["chamadas"]
            if p["ing"]["status"] == "OK":
                nspc = br(p["ing"]["t"] * 1e9 / c, 2)
                tt = ms(p["ing"])
            else:
                nspc = "--"
                tt = "$>40$\\,s"
            pref = f"\\multirow{{{len(sel)}}}{{*}}{{${A}$}} & \\multirow{{{len(sel)}}}{{*}}{{{br(v['r'], 4)}}}" if k == 0 else " & "
            L.append(f"{pref} & {p['m']} & {pot10(c)} & {tt} & {nspc} & {ms(p['pd'])} \\\\")
        L.append("\\midrule")
    L = L[:-1]
    escreve("t1034ing", r"""\begin{table}[H]
\centering
\caption{Problema 1034: recursão ingênua. $C(M)$ é o número exato de chamadas, obtido pela Equação~\eqref{eq:chamadas}; $\rho$ é a raiz característica do Teorema~\ref{teo:expo}. A coluna ns/chamada, aproximadamente constante, confirma que o tempo é $\Theta(C(M))$. A PD resolve as mesmas instâncias no piso de medição. Limite local: 40\,s.}
\label{tab:1034ing}
\small
\begin{tabular}{cc rrrrr}
\toprule
$A$ & $\rho$ & $M$ & $C(M)$ & Ingênua (ms) & ns/chamada & PD (ms) \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


def t1034pdN():
    d = J("e1034dp")
    L = []
    for x in d["porN"]:
        L.append(f"{x['n']} & {ms(x['pd'])} & {br(x['pd']['t'] * 1e9 / (x['n'] * x['m']), 2)} & {mb(x['pd'])} & {ms(x['gu'])} \\\\")
    tab = J("e1034tab")
    L2 = []
    for x in tab:
        if x["nome"] not in ("Beecrowd-ex1", "Beecrowd-ex2", "Sint-M1", "Sint-M2", "Sint-G1", "Sint-G2"):
            continue
        ing = x["ing"]
        if ing["status"] == "OK":
            ti = ms(ing)
        elif ing["status"] == "TLE":
            ti = "$>30$\\,s"
        else:
            ti = "RE"
        est = f"$\\approx 10^{{{x['log10_chamadas'] + math.log10(ns_por_chamada()):.0f}}}$\\,s"
        nome = x["nome"].replace("Beecrowd-ex", "Exemplo ").replace("Sint-", "Sintética ")
        L2.append(f"{nome} & {x['n']} & {inteiro(x['m'])} & {ti} & {est} & {ms(x['pd'])} & "
                  f"{veredito(ing, 3)} / {veredito(x['pd'], 3)} \\\\")
    escreve("t1034pdN", r"""\begin{table}[H]
\centering
\caption{Problema 1034: recursão ingênua $\times$ PD em instâncias do enunciado (Exemplos 1 e 2) e sintéticas com $N = 25$. A estimativa da ingênua usa $C(M)$ e o custo mediano medido de """ + br(ns_por_chamada() * 1e9, 2) + r"""\,ns por chamada. RE = falha de segmentação por estouro da pilha.}
\label{tab:1034limite}
\small
\begin{tabular}{lrrrrrc}
\toprule
Instância & $N$ & $M$ & Ingênua & Estimativa & PD (ms) & Veredito ing. / PD \\
\midrule
""" + "\n".join(L2) + r"""
\bottomrule
\end{tabular}
\end{table}

\begin{table}[H]
\centering
\caption{Problema 1034: tempo da PD em função do número $N$ de tipos de blocos, com $M = 10^6$ fixo. A coluna ns$/(NM)$ estima o custo por atualização da tabela.}
\label{tab:1034N}
\small
\begin{tabular}{rrrrr}
\toprule
$N$ & PD (ms) & ns$/(N M)$ & Memória PD (MB) & Guloso (ms) \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


def t1034bits():
    d = J("e1034dp")["porM"]
    L = []
    ant = None
    for x in d:
        razao = br(x["pd"]["t"] / ant, 2) if ant else "--"
        ant = x["pd"]["t"]
        L.append(f"{x['k']} & {inteiro(x['m'])} & {ms(x['pd'])} & {razao} & {mb(x['pd'])} & {ms(x['gu'])} \\\\")
    escreve("t1034bits", r"""\begin{table}[H]
\centering
\caption{Problema 1034: PD e heurística gulosa para $M = 2^k$ ($N = 25$ blocos fixos). Cada bit adicional em $M$ dobra o tempo e a memória da PD (razão $t_k / t_{k-1} \to 2$ quando o custo deixa de ser dominado pelo piso de medição), enquanto o guloso permanece no piso.}
\label{tab:1034bits}
\small
\begin{tabular}{rrrrrr}
\toprule
$k$ (bits) & $M = 2^k$ & PD (ms) & $t_k/t_{k-1}$ & Memória PD (MB) & Guloso (ms) \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


def t1034gap():
    g = J("e1034gap")
    L = []
    for x in g["porN"]:
        L.append(f"{x['n']} & {x['qtd']} & {x['subotimas']} ({br(100 * x['subotimas'] / x['qtd'], 1)}\\%) & "
                 f"{br(x['razao_media'], 3)} & {br(x['razao_max'], 2)} & {br(x['dif_media'], 2)} & {x['dif_max']} \\\\")
    G = g["grandes"]
    L.append("\\midrule")
    L.append(f"2--25 (grandes) & {G['qtd']} & {G['subotimas']} ({br(100 * G['subotimas'] / G['qtd'], 1)}\\%) & "
             f"{br(G['razao_media'], 4)} & {br(G['razao_max'], 3)} & -- & -- \\\\")
    P = []
    for x in g["pior_caso"]:
        P.append(f"$\\{{1, {x['c']}, {x['c'] + 1}\\}}$ & {x['m']} & {x['gu']} & {x['pd']} & {br(x['gu'] / x['pd'], 1)} & {x['gu'] - x['pd']} \\\\")
    escreve("t1034gap", r"""\begin{table}[H]
\centering
\caption{Qualidade da heurística gulosa. Linhas superiores: 1.000 instâncias por valor de $N$, blocos distintos em $[2, 100]$ mais o bloco 1, e $M$ uniforme em $[1, 10^4]$. Linha inferior: 300 instâncias com $N$ uniforme em $[2, 25]$ e $M$ uniforme em $[1, 10^6]$. Razão = $\gul/\opt$; diferença = $\gul - \opt$.}
\label{tab:1034gap}
\small
\begin{tabular}{lrrrrrr}
\toprule
$N$ & Instâncias & Subótimas & Razão média & Razão máx. & Dif. média & Dif. máx. \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}

\begin{table}[H]
\centering
\caption{Família de pior caso $A = \{1, c, c+1\}$, $M = 2c$: o guloso usa $c$ blocos ($c+1$ e $c-1$ unidades) e o ótimo usa $2$ ($c + c$).}
\label{tab:1034pior}
\small
\begin{tabular}{lrrrrr}
\toprule
$A$ & $M$ & $\gul$ & $\opt$ & $\gul/\opt$ & $\gul - \opt$ \\
\midrule
""" + "\n".join(P) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


def t1034comp():
    tab = J("e1034tab")
    L = []
    for x in tab:
        ing = x["ing"]
        if ing["status"] == "OK":
            ti, ri = ms(ing), ing["saida"][0]
        else:
            ti = "TLE" if ing["status"] == "TLE" else "RE"
            ti += f" ($10^{{{x['log10_chamadas'] + math.log10(ns_por_chamada()):.0f}}}$\\,s)"
            ri = "--"
        g, p = int(x["gu"]["saida"][0]), int(x["pd"]["saida"][0])
        gap = f"+{g - p} ({br(100 * (g - p) / p, 2)}\\%)" if g > p else "0"
        nome = x["nome"].replace("Beecrowd-ex", "Beecrowd ex.~")
        L.append(f"{nome} & {x['n']} & {pot10(x['m']) if x['m'] >= 1000 else x['m']} & {ti} & {ri} & "
                 f"{ms(x['gu'])} & {inteiro(g)} & {ms(x['pd'])} & {inteiro(p)} & {gap} \\\\")
    escreve("t1034comp", r"""\begin{table}[H]
\centering
\caption{Comparação das três abordagens no problema 1034. Tempos em ms (limite local de 30\,s para a ingênua; entre parênteses, a estimativa pelo número de chamadas $C(M)$ a """ + br(ns_por_chamada() * 1e9, 2) + r"""\,ns por chamada). ``Res.'' = número de blocos devolvido. Gap = $\gul - \opt$ (entre parênteses, relativo a $\opt$). As instâncias \emph{Contraex} são contraexemplos construídos para o guloso; \emph{Sint-X} excedem o limite $M \le 10^6$ do enunciado.}
\label{tab:1034comp}
\footnotesize
\setlength{\tabcolsep}{3.2pt}
\begin{tabular}{lrrrrrrrrr}
\toprule
& & & \multicolumn{2}{c}{Ingênua} & \multicolumn{2}{c}{Gulosa} & \multicolumn{2}{c}{PD} & \\
\cmidrule(lr){4-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}
Instância & $N$ & $M$ & Tempo & Res. & Tempo & Res. & Tempo & Res. & Gap \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


def t1034extra():
    e = J("e_extra")
    L = []
    for x in e["1034"]:
        mm = f"$2^{{{x['m'].bit_length() - 1}}}$" if x['m'] & (x['m'] - 1) == 0 else pot10(x['m'])
        o, g = int(x['lim']['saida'][0]), int(x['gu']['saida'][0])
        L.append(f"{mm} & "
                 f"{ms(x['pd']) if x['pd'] else 'inviável'} & {mb(x['pd']) if x['pd'] else '--'} & "
                 f"{ms(x['lim'])} & {mb(x['lim'])} & {inteiro(o)} & "
                 f"{'+' + str(g - o) if g > o else '0'} \\\\")
    escreve("t1034lim", r"""\begin{table}[H]
\centering
\caption{PD clássica $\Theta(NM)$ $\times$ PD limitada $\Oh(N a_{\max}^2)$ (Proposição~\ref{prop:limitada}), com os mesmos 25 blocos ($a_{\max} = 100$). Para $M \ge 10^9$ a PD clássica exigiria ao menos 4\,GB de tabela.}
\label{tab:1034lim}
\small
\begin{tabular}{rrrrrrr}
\toprule
$M$ & PD (ms) & Mem. PD (MB) & PD limitada (ms) & Mem. lim. (MB) & $\opt$ & $\gul - \opt$ \\
\midrule
""" + "\n".join(L) + r"""
\bottomrule
\end{tabular}
\end{table}
""")
    R = []
    for x in e["reducao"]:
        S = "\\{" + ",".join(map(str, x["s"])) + "\\}"
        bl = ", ".join(map(str, x["blocos"])) if len(x["blocos"]) <= 7 else ", ".join(map(str, x["blocos"][:4])) + ", \\ldots"
        R.append(f"${S}$ & {x['t']} & {'sim' if x['subset_sum'] else 'não'} & {inteiro(x['M'])} & {x['K']} & {x['opt']} & "
                 f"{'sim' if x['opt'] <= x['K'] else 'não'} \\\\")
    escreve("t1034red", r"""\begin{table}[H]
\centering
\caption{Validação empírica da redução \prob{Subset-Sum} $\le_p$ \prob{Min-Blocos-Dec}: para cada instância $(S, t)$ construiu-se $(A, M, K)$ e calculou-se $\opt(A, M)$ com a PD. A resposta ``$\opt \le K$?'' coincide com a resposta de \prob{Subset-Sum} em todos os casos.}
\label{tab:1034red}
\small
\begin{tabular}{lrcrrrc}
\toprule
$S$ & $t$ & Subset-Sum? & $M$ & $K$ & $\opt(A, M)$ & $\opt \le K$? \\
\midrule
""" + "\n".join(R) + r"""
\bottomrule
\end{tabular}
\end{table}
""")


if __name__ == "__main__":
    for f in (t1088, t2095, t1034ing, t1034pdN, t1034bits, t1034gap, t1034comp, t1034extra):
        f()
        print("ok", f.__name__)
