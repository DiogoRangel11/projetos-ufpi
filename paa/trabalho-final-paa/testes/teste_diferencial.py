#!/usr/bin/env python3
"""Testes diferenciais automatizados: compara, em instancias pequenas
aleatorias, as saidas das solucoes ineficientes (oraculos exatos) com as
solucoes otimas. Executar a partir da raiz do projeto apos `make`.
Uso: python3 testes/teste_diferencial.py [REPETICOES]
"""
import random, subprocess, sys

R = int(sys.argv[1]) if len(sys.argv) > 1 else 300
rng = random.Random(2026)

def run(cmd, data, timeout=30):
    return subprocess.run(cmd, input=data, capture_output=True, text=True,
                          timeout=timeout).stdout.split()

def t1088():
    falhas = 0
    for _ in range(R):
        casos = []
        for _ in range(rng.randint(1, 5)):
            n = rng.randint(2, 60)
            p = list(range(1, n + 1)); rng.shuffle(p)
            casos.append(f"{n} " + " ".join(map(str, p)))
        data = "\n".join(casos) + "\n0\n"
        outs = [run(["bin/1088_forcabruta"], data),
                run(["bin/1088_divisaoeconquista"], data),
                run(["bin/1088_ciclos"], data),
                run(["python3", "-I", "1088/bruto.py"], data),
                run(["python3", "-I", "1088/divisaoeconquista.py"], data)]
        falhas += any(o != outs[0] for o in outs)
    return falhas

def t2095():
    falhas = 0
    for _ in range(R):
        n = rng.randint(1, 8); v = rng.choice([3, 10, 10**9])
        q = [rng.randint(1, v) for _ in range(n)]
        g = [rng.randint(1, v) for _ in range(n)]
        data = f"{n}\n{' '.join(map(str, q))}\n{' '.join(map(str, g))}\n"
        outs = [run([f"bin/2095_{p}"], data) for p in ("bruta", "quadratica", "gulosa")]
        falhas += any(o != outs[0] for o in outs)
    return falhas

def t1034():
    falhas = difer_guloso = 0
    for _ in range(R):
        k = rng.randint(1, 5)
        blocos = [1] + rng.sample(range(2, 15), k - 1)
        m = rng.randint(1, 22)
        data = f"1\n{k} {m}\n{' '.join(map(str, blocos))}\n"
        ing = run(["bin/1034_Ingenuo"], data)
        pd = run(["bin/1034_PD"], data)
        gu = run(["bin/1034_Guloso"], data)
        lim = run(["bin/1034_PDLimitada"], data)
        falhas += (ing != pd) + (lim != pd)
        difer_guloso += gu != pd
        assert int(gu[0]) >= int(pd[0])  # guloso nunca e melhor que o otimo
    return falhas, difer_guloso

def t1034_grande():
    """PD x PD limitada (extensao) com M ate 10^5 e blocos ate 100."""
    falhas = 0
    linhas = [str(R)]
    for _ in range(R):
        k = rng.randint(1, 25)
        b = [1] + rng.sample(range(2, 101), k - 1)
        linhas += [f"{k} {rng.randint(1, 10**5)}", " ".join(map(str, b))]
    data = "\n".join(linhas) + "\n"
    return int(run(["bin/1034_PD"], data) != run(["bin/1034_PDLimitada"], data))

if __name__ == "__main__":
    print(f"1088: {t1088()} divergencias em {R} lotes (C++ forca bruta, C++ D&C, C++ ciclos, Python x2)")
    print(f"2095: {t2095()} divergencias em {R} instancias (permutacoes, O(N^2), guloso)")
    f, d = t1034()
    print(f"1034: {f} divergencias (Ingenuo x PD, PD limitada x PD) em {R} instancias; "
          f"guloso subotimo em {d}/{R}")
    print(f"1034 (M ate 10^5): PD x PD limitada -> {t1034_grande()} lote(s) divergente(s)")
