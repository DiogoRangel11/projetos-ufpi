// 1034 - Festival de Estatuas de Gelo
// Heuristica GULOSA (Parte 2): escolhe sempre o maior bloco cujo
// comprimento nao excede o comprimento restante.
//
// Complexidade: O(N log N) para ordenar + O(N) para a varredura.
// Como o bloco de comprimento 1 sempre existe, a heuristica sempre
// produz uma decomposicao valida, mas NAO necessariamente a minima.
#include <algorithm>
#include <functional>
#include <iostream>
#include <vector>

using namespace std;

long long calculaGuloso(vector<int> blocos, long long comprimento) {
    // Ordena os blocos do maior para o menor: O(N log N)
    sort(blocos.begin(), blocos.end(), greater<int>());

    long long usados = 0;
    long long resto = comprimento;

    // Para cada tamanho (do maior para o menor), usa tantas copias
    // quanto couberem no restante. Isso equivale a escolher, repetidas
    // vezes, o maior bloco <= resto, mas em O(1) por tipo de bloco
    // (divisao inteira) em vez de O(M) iteracoes.
    for (int b : blocos) {
        if (resto == 0) break;
        usados += resto / b;  // quantas copias de b cabem
        resto %= b;           // comprimento que ainda falta
    }
    return usados;  // resto == 0, pois o bloco 1 sempre existe
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int instancia;
    if (!(cin >> instancia)) return 0;

    while (instancia--) {
        int n_blocos;
        long long comprimento;
        cin >> n_blocos >> comprimento;

        vector<int> tam_blocos(n_blocos);
        for (int i = 0; i < n_blocos; i++) cin >> tam_blocos[i];

        cout << calculaGuloso(tam_blocos, comprimento) << "\n";
    }
    return 0;
}
