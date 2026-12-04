# Trabalho Final de PAA (UFPI) – Problemas Beecrowd 1088, 2095 e 1034

Relatório: `relatorio/relatorio.pdf` (fonte LaTeX em `relatorio/main.tex`, estilo SBC).

## Estrutura
```
Makefile                 compila todos os programas (g++ -std=c++17 -O2)
1088/  forcabruta.cpp  divisaoeconquista.cpp  ciclos.cpp (extensão O(N))
       bruto.py  divisaoeconquista.py        protótipos Python (só validação)
2095/  bruta.cpp  quadratica.cpp  gulosa.cpp
1034/  1034_Ingenuo.cpp   recursão exaustiva (era "1034_Guloso.cpp" no pacote original)
       1034_Guloso.cpp    heurística gulosa (maior bloco que cabe)
       1034_PD.cpp        programação dinâmica bottom-up
       1034_PDLimitada.cpp  extensão O(N·amax²), independente de M
geradores/               gen_1088.py  gen_2095.py  gen_1034.py
instancias/exemplos/     exemplos dos enunciados (.in/.out)
testes/                  testa_exemplos.sh  teste_diferencial.py
bench/                   medidor.c runner.py experimentos.py gera_tabelas.py graficos.py graficos.gp
resultados/              JSON/CSV das medições usadas no relatório + log.txt
relatorio/               main.tex  sbc-template.sty  tabelas/  figs/  relatorio.pdf
```

## Compilar e testar
```sh
make
sh testes/testa_exemplos.sh              # exemplos dos enunciados
python3 testes/teste_diferencial.py 300  # testes diferenciais aleatórios
./bin/2095_gulosa < instancias/exemplos/2095_b.in
```

## Gerar instâncias
```sh
python3 geradores/gen_1088.py 100000 20 aleatoria 99 > estresse.in   # N CASOS TIPO SEMENTE
python3 geradores/gen_2095.py 100000 7 > guerra.in                   # S SEMENTE [VMAX]
python3 geradores/gen_1034.py 10 25 1000000 42 > gelo.in             # T N M SEMENTE [AMAX]
```

## Reproduzir experimentos, tabelas, figuras e PDF
```sh
gcc -O2 bench/medidor.c -o bench/medidor
cd bench
python3 experimentos.py todos   # ~35 min (ou um de: e1088 e2095 e1034dp e1034ing e1034gap e1034tab e_extra)
python3 gera_tabelas.py         # relatorio/tabelas/*.tex
python3 graficos.py             # relatorio/figs/*.pdf e resultados/csv/*.csv  (matplotlib)
gnuplot graficos.gp             # alternativa em Gnuplot
cd ../relatorio && pdflatex main && pdflatex main
```
Medições originais: Intel Xeon 2,30 GHz (2 vCPUs, KVM), Ubuntu 24.04.5, g++ 13.3.0, `-std=c++17 -O2`.

Observação: os scripts Python de `1088/` servem apenas para validar a lógica; todas as medições
de tempo usam os binários C++ (o overhead do interpretador provocaria TLE no Beecrowd).
