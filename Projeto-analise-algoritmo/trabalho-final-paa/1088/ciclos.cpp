// 1088 - Bolhas e Baldes
// EXTENSAO (Licoes Aprendidas): a resposta depende apenas da PARIDADE do
// numero de inversoes, que e a paridade da permutacao. Toda permutacao com
// c ciclos disjuntos e produto de (N - c) transposicoes, logo
//        I(pi) mod 2 = (N - c(pi)) mod 2.
// Contar ciclos custa Theta(N) tempo e Theta(N) memoria (vetor de visitados).
#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int n;
    while (cin >> n && n != 0) {
        vector<int> p(n + 1);
        for (int k = 1; k <= n; k++) cin >> p[k];
        vector<char> visitado(n + 1, 0);
        int ciclos = 0;
        for (int i = 1; i <= n; i++) {
            if (visitado[i]) continue;
            ciclos++;                       // novo ciclo encontrado
            for (int j = i; !visitado[j]; j = p[j]) visitado[j] = 1;
        }
        cout << (((n - ciclos) & 1) ? "Marcelo" : "Carlos") << "\n";
    }
    return 0;
}
