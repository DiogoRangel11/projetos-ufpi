#!/usr/bin/env python3
"""Gerador de instancias para o problema 2095 (Guerra).
Uso: gen_2095.py N SEMENTE [VMAX]
Forcas sorteadas uniformemente em [1, VMAX] (padrao 10^9) para os dois exercitos.
"""
import random, sys

def main():
    n, sem = int(sys.argv[1]), int(sys.argv[2])
    vmax = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    rng = random.Random(sem)
    q = [rng.randint(1, vmax) for _ in range(n)]
    g = [rng.randint(1, vmax) for _ in range(n)]
    print(n)
    print(" ".join(map(str, q)))
    print(" ".join(map(str, g)))

if __name__ == "__main__":
    main()
