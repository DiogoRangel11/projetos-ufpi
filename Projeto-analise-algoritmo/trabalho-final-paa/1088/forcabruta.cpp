#include <iostream>
#include <vector>
#include <string>
#include <utility> // Para std::swap

using namespace std;

int main() {
    // Acelera a leitura e escrita no terminal/juiz online
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    vector<string> jogadores = {"Marcelo", "Carlos"};
    int n;

    // Lê o tamanho N de cada caso até encontrar 0 ou fim de arquivo
    while (cin >> n && n != 0) {
        // Cria um vetor de tamanho n + 1 para manter os índices de 1 até n
        vector<int> num(n + 1);
        num[0] = n;

        for (int k = 1; k <= n; k++) {
            cin >> num[k];
        }

        int i = 1;
        string jogador_atual = "Carlos";
        int flag = 0;

        while (i < num[0]) {
            bool trocou = false;

            for (int j = 1; j < num[0]; j++) {
                if (num[j] > num[j + 1]) {
                    swap(num[j], num[j + 1]);
                    jogador_atual = jogadores[flag];
                    flag = 1 - flag;
                    trocou = true;
                }
            }

            if (!trocou) {
                break;
            }
            i++;
        }

        cout << jogador_atual << "\n";
    }

    return 0;
}