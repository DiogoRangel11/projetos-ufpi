#include <iostream>
#include <vector>
#include <utility> // Para std::pair

using namespace std;

// Retorna um par contendo: {vetor_ordenado, numero_de_inversoes}
pair<vector<int>, long long> divisao_conquista(const vector<int>& lista) {
    if (lista.size() <= 1) {
        return {lista, 0};
    }

    size_t meio = lista.size() / 2;

    // Equivalente ao fatiamento lista[:meio] e lista[meio:] do Python
    vector<int> metade_esq(lista.begin(), lista.begin() + meio);
    vector<int> metade_dir(lista.begin() + meio, lista.end());

    auto res_esq = divisao_conquista(metade_esq);
    auto res_dir = divisao_conquista(metade_dir);

    vector<int>& esquerda = res_esq.first;
    vector<int>& direita = res_dir.first;
    long long inversoes = res_esq.second + res_dir.second;

    vector<int> resultado;
    resultado.reserve(lista.size()); // Pré-aloca memória para evitar realocações

    size_t i = 0, j = 0;
    size_t tam_esq = esquerda.size();

    while (i < tam_esq && j < direita.size()) {
        if (esquerda[i] <= direita[j]) {
            resultado.push_back(esquerda[i]);
            i++;
        } else {
            resultado.push_back(direita[j]);
            // Todos os elementos restantes em 'esquerda' formam inversão com direita[j]
            inversoes += (tam_esq - i);
            j++;
        }
    }

    // Equivalente ao resultado.extend(esquerda[i:]) e resultado.extend(direita[j:])
    while (i < tam_esq) {
        resultado.push_back(esquerda[i]);
        i++;
    }
    while (j < direita.size()) {
        resultado.push_back(direita[j]);
        j++;
    }

    return {resultado, inversoes};
}

int main() {
    // Otimização de entrada e saída rápida em C++
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n;
    while (cin >> n && n != 0) {
        vector<int> sequencia(n);
        for (int k = 0; k < n; k++) {
            cin >> sequencia[k];
        }

        auto resposta = divisao_conquista(sequencia);
        long long total_inversoes = resposta.second;

        if (total_inversoes % 2 == 1) {
            cout << "Marcelo\n";
        } else {
            cout << "Carlos\n";
        }
    }

    return 0;
}