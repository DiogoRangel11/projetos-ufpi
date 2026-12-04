#!/usr/bin/env python3
"""Gerador de instancias para o problema 1034 (Festival de Estatuas de Gelo).
Uso: gen_1034.py T N M SEMENTE [AMAX]
Gera T instancias com N tipos de blocos (sempre incluindo o bloco 1,
demais distintos sorteados em [2, AMAX], padrao AMAX = 100) e comprimento M.
Se M <= 0, sorteia M uniformemente em [1, |M|] para cada instancia.
"""
import random, sys

def main():
    t, n, m, sem = map(int, sys.argv[1:5])
    amax = int(sys.argv[5]) if len(sys.argv) > 5 else 100
    rng = random.Random(sem)
    out = [str(t)]
    for _ in range(t):
        k = min(n, amax)
        blocos = [1] + rng.sample(range(2, amax + 1), k - 1)
        rng.shuffle(blocos)
        mm = m if m > 0 else rng.randint(1, -m)
        out.append(f"{k} {mm}")
        out.append(" ".join(map(str, blocos)))
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
