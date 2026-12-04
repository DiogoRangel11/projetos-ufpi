// 1034 - Festival de Estatuas de Gelo
// EXTENSAO (Parte 2 - Reflexao Integrada): PD cujo tamanho da tabela depende
// de a_max (maior bloco) e NAO de M.
//
// Lema (pombos): numa solucao otima, ha no maximo a_max - 1 blocos diferentes
// do maior. Se houvesse t >= a_max deles, as somas de prefixo modulo a_max
// teriam repeticao, logo algum subconjunto nao vazio de s desses blocos soma
// q * a_max com q < s (cada bloco < a_max); trocar esses s blocos por q copias
// de a_max reduziria a contagem -- contradicao.
// Logo a parte "nao maxima" soma no maximo L = (a_max - 1)^2 e
//   OPT(M) = min { dp[s] + (M - s) / a_max : s <= min(M, L), s = M (mod a_max) }.
// Tempo: O(N * a_max^2); memoria: O(a_max^2). Independe de M (M ate 10^18).
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

long long calculaMinimoLimitado(const vector<int>& blocos, long long M) {
    long long amax = *max_element(blocos.begin(), blocos.end());
    long long L = min(M, (amax - 1) * (amax - 1));
    const int INF = 1e9;
    vector<int> dp(L + 1, INF);
    dp[0] = 0;
    for (long long i = 1; i <= L; i++)
        for (int b : blocos)
            if (i - b >= 0 && dp[i - b] + 1 < dp[i]) dp[i] = dp[i - b] + 1;

    long long melhor = (long long)4e18;
    for (long long s = M % amax; s <= L; s += amax)  // s = M (mod a_max)
        if (dp[s] < INF) melhor = min(melhor, dp[s] + (M - s) / amax);
    return melhor;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int instancia;
    if (!(cin >> instancia)) return 0;
    while (instancia--) {
        int n; long long M;
        cin >> n >> M;
        vector<int> blocos(n);
        for (int i = 0; i < n; i++) cin >> blocos[i];
        cout << calculaMinimoLimitado(blocos, M) << "\n";
    }
    return 0;
}
