#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Solução de força bruta recursiva (Exponencial)
int calculaMinimoExponencial(const vector<int>& blocos, int resto) {
    // Caso base: se o resto for 0, encontramos um caminho válido
    if (resto == 0) return 0;
    
    // Se o resto for menor que 0, o caminho ultrapassou o comprimento alvo (inválido)
    if (resto < 0) return 1e9; 

    int min_blocos = 1e9;

    // Tenta subtrair recursivamente cada bloco disponível
    for (int b : blocos) {
        int resultado = calculaMinimoExponencial(blocos, resto - b);
        if (resultado != 1e9) {
            min_blocos = min(min_blocos, resultado + 1);
        }
    }

    return min_blocos;
}

int main() {
    // Otimização para leitura e escrita rápida
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int instancia;
    if (!(cin >> instancia)) return 0;

    // Processa cada caso de teste
    while (instancia--) {
        int n_blocos, comprimento;
        cin >> n_blocos >> comprimento;

        vector<int> tam_blocos(n_blocos);
        for (int i = 0; i < n_blocos; i++) {
            cin >> tam_blocos[i];
        }

        // Executa a força bruta exponencial
        int ret = calculaMinimoExponencial(tam_blocos, comprimento);
        cout << ret << "\n";
    }

    return 0;
}