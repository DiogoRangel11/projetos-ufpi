// 2095 - Guerra
// Variante INTERMEDIARIA O(N^2): mesmo criterio guloso da solucao
// otima, mas sem ordenar o exercito da Nlogonia. Para cada soldado
// da Quadradonia (em ordem crescente de forca), percorre linearmente
// todo o vetor da Nlogonia procurando o MENOR soldado ainda livre que
// seja estritamente mais forte.
//
// Complexidade: O(N log N) para ordenar Quadradonia + O(N^2) da busca.
#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    if (!(cin >> n)) return 0;

    vector<int> quad(n), nog(n);
    for (int i = 0; i < n; i++) cin >> quad[i];
    for (int i = 0; i < n; i++) cin >> nog[i];

    sort(quad.begin(), quad.end());
    vector<char> usado(n, 0);

    int vitorias = 0;
    for (int i = 0; i < n; i++) {
        int melhor = -1;  // indice do menor vencedor disponivel
        for (int j = 0; j < n; j++) {  // busca linear: O(N)
            if (!usado[j] && nog[j] > quad[i] &&
                (melhor == -1 || nog[j] < nog[melhor]))
                melhor = j;
        }
        if (melhor != -1) {
            usado[melhor] = 1;
            vitorias++;
        }
    }

    cout << vitorias << "\n";
    return 0;
}
