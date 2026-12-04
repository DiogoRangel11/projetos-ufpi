#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    
    int n;
    int ins;
    if (!(cin >> n)) return 0;

    vector<int> quad(n), nog(n);
    for (int i = 0; i < n; i++){
        cin >> quad[i];
    }
    for (int i = 0; i < n; i++){
        cin >> nog[i];
    }
    
   sort(nog.begin(), nog.end());

    int melhor = 0;
    do {
        int vitorias = 0;
        for (int i = 0; i < n; i++)
            if (nog[i] > quad[i]) vitorias++;

        melhor = max(melhor, vitorias);
        if (melhor == n) break;          
    } while (next_permutation(nog.begin(), nog.end()));

    cout << melhor << "\n";
    return 0;
}
