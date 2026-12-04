/* medidor.c - executa PROGRAMA < ENTRADA > SAIDA e imprime
 * "<tempo_s> <pico_KB> <status>" (status: OK | TLE | RE).
 * Mede tempo de parede (CLOCK_MONOTONIC) e ru_maxrss do filho via wait4.
 * Uso: medidor TIMEOUT_S ENTRADA SAIDA PROGRAMA */
#define _GNU_SOURCE
#include <fcntl.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <sys/time.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

static pid_t filho;
static volatile sig_atomic_t estourou = 0;
static void alarme(int s) { (void)s; estourou = 1; kill(filho, SIGKILL); }

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "uso: %s TIMEOUT ENTRADA SAIDA PROG\n", argv[0]); return 2; }
    double limite = atof(argv[1]);
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    filho = fork();
    if (filho == 0) {
        int in = open(argv[2], O_RDONLY), out = open(argv[3], O_WRONLY | O_CREAT | O_TRUNC, 0644);
        dup2(in, 0); dup2(out, 1);
        execv(argv[4], &argv[4]);
        _exit(127);
    }
    signal(SIGALRM, alarme);
    struct itimerval it = {{0, 0}, {(long)limite, (long)((limite - (long)limite) * 1e6)}};
    setitimer(ITIMER_REAL, &it, NULL);
    int status; struct rusage ru;
    while (wait4(filho, &status, 0, &ru) < 0) {}
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double dt = (t1.tv_sec - t0.tv_sec) + (t1.tv_nsec - t0.tv_nsec) / 1e9;
    const char *st = estourou ? "TLE" : (WIFEXITED(status) && WEXITSTATUS(status) == 0 ? "OK" : "RE");
    printf("%.6f %ld %s\n", dt, ru.ru_maxrss, st);
    return 0;
}
