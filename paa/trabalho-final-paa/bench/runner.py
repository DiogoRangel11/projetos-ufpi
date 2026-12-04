"""Utilitario de medicao usado por todos os experimentos.

Delega a execucao ao auxiliar `medidor` (bench/medidor.c), que faz
fork/exec do binario C++ com stdin redirecionado e reporta:
  * tempo de parede (CLOCK_MONOTONIC), incluindo criacao do processo e E/S;
  * pico de memoria residente do processo (ru_maxrss, KB) via wait4;
  * status: OK, TLE (limite local estourado) ou RE (erro de execucao).
"""
import os, statistics, subprocess, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
MEDIDOR = os.path.join(AQUI, "medidor")


def executa(binario, arq_entrada, timeout):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        saida_arq = tmp.name
    try:
        r = subprocess.run([MEDIDOR, str(timeout), arq_entrada, saida_arq,
                            os.path.abspath(binario)],
                           capture_output=True, text=True, check=True)
        t, mem, st = r.stdout.split()
        with open(saida_arq) as f:
            saida = f.read().split()
    finally:
        os.unlink(saida_arq)
    return float(t), int(mem), st, saida


def mede(binario, arq_entrada, reps=3, timeout=60):
    """Mediana de `reps` execucoes.
    Retorna dict {t: seg | None, mem: KB, status, saida}."""
    tempos, pico, saida = [], 0, None
    for _ in range(reps):
        t, mem, st, s = executa(binario, arq_entrada, timeout)
        pico = max(pico, mem)
        if st != "OK":
            return {"t": None, "mem": pico, "status": st, "saida": None}
        tempos.append(t)
        saida = s
    return {"t": statistics.median(tempos), "mem": pico, "status": "OK", "saida": saida}
