#!/usr/bin/env python3
"""Gerador de instancias para o problema 1088 (Bolhas e Baldes).
Uso: gen_1088.py N CASOS TIPO SEMENTE
TIPO: aleatoria | invertida | ordenada | quase (quase ordenada)
Cada caso ocupa uma linha "N p1 ... pN"; a entrada termina com "0".
"""
import random, sys

def caso(n, tipo, rng):
    p = list(range(1, n + 1))
    if tipo == "aleatoria":
        rng.shuffle(p)
    elif tipo == "invertida":
        p.reverse()
    elif tipo == "quase":  # ~1% de trocas adjacentes aleatorias
        for _ in range(max(1, n // 100)):
            i = rng.randrange(n - 1)
            p[i], p[i + 1] = p[i + 1], p[i]
    return p

def main():
    n, casos, tipo, sem = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    rng = random.Random(sem)
    out = []
    for _ in range(casos):
        out.append(str(n) + " " + " ".join(map(str, caso(n, tipo, rng))))
    out.append("0")
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
