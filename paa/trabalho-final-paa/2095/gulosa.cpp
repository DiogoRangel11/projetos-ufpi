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
    
    sort(quad.begin(), quad.end());
    sort(nog.begin(), nog.end());

    int j = 0, vitorias = 0;
    for (int i = 0; i < n; i++) {
        if (nog[i] > quad[j]) {
            vitorias++;
            j++;
        }
    }

    cout << vitorias << "\n";
    return 0;
}
