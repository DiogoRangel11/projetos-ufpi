#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

// Solução com Programação Dinâmica (Bottom-Up)
int calculaMinimoPD(const vector<int>& blocos, int comprimento) {
    // Cria um vetor de DP com tamanho (comprimento + 1) preenchido com um valor alto ("infinito")
    vector<int> dp(comprimento + 1, 1e9);
    
    // Para formar o comprimento 0, precisamos de 0 blocos
    dp[0] = 0;

    // Preenche a tabela de 1 até o comprimento desejado
    for (int i = 1; i <= comprimento; i++) {
        for (int b : blocos) {
            if (i - b >= 0) {
                dp[i] = min(dp[i], dp[i - b] + 1);
            }
        }
    }

    return dp[comprimento];
}

int main(){
    int instancia;
    std::cin >> instancia; // Lê o número de instâncias

    // Loop para processar cada caso de teste
    while(instancia--) {
        int n_blocos, comprimento;
        std::cin >> n_blocos >> comprimento;

        vector<int> tam_blocos(n_blocos);

        for(int i = 0; i < n_blocos; i++){
            std::cin >> tam_blocos[i];
        }

        int ret = calculaMinimoPD(tam_blocos, comprimento);
        std::cout << ret << endl;
    }

    return 0;
}