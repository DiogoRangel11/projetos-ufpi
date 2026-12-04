# graficos.gp - versao Gnuplot das figuras (executar dentro de bench/,
# apos `python3 graficos.py`, que exporta ../resultados/csv/*.csv).
set datafile separator ","
set terminal pdfcairo enhanced font "Times,10" size 5.2in,3.2in
set grid lc rgb "#e7e7e7"
set border 3 lc rgb "#c2c2c2"
set tics nomirror textcolor rgb "#666666"
set key top left noenhanced
set logscale y
set ylabel "Tempo (ms)"

# Figura 1 - problema 1088
set output "../relatorio/figs/gp_1088.pdf"
set logscale x
set xlabel "Tamanho da permutacao N"
plot "../resultados/csv/1088.csv" every ::1 using 1:2 with linespoints lw 2 pt 7 lc rgb "#f47230" title "Forca bruta (Bubble Sort)", \
     ""                           every ::1 using 1:3 with linespoints lw 2 pt 5 lc rgb "#257de0" title "Divisao e conquista (Merge Sort)", \
     3000 with lines dt 2 lc rgb "#666666" title "TL = 3 s"

# Figura 2 - problema 2095
set output "../relatorio/figs/gp_2095.pdf"
set xlabel "Numero de soldados S"
set key bottom right
plot "../resultados/csv/2095.csv" every ::1 using 1:2 with linespoints lw 2 pt 7 lc rgb "#f47230" title "Permutacoes O(S!S)", \
     ""                           every ::1 using 1:3 with linespoints lw 2 pt 9 lc rgb "#00b894" title "Pareamento O(S^2)", \
     ""                           every ::1 using 1:4 with linespoints lw 2 pt 5 lc rgb "#257de0" title "Guloso O(S log S)", \
     1000 with lines dt 2 lc rgb "#666666" title "TL = 1 s"

# Figura 3 - problema 1034, PD x numero de bits de M
set output "../relatorio/figs/gp_1034_bits.pdf"
unset logscale x
set xlabel "k = bits de M (M = 2^k)"
set key top left
plot "../resultados/csv/1034_bits.csv" every ::1 using 1:3 with linespoints lw 2 pt 5 lc rgb "#257de0" title "PD Theta(N 2^k)", \
     ""                                every ::1 using 1:4 with linespoints lw 2 pt 7 lc rgb "#f47230" title "Guloso"

# Figura 4 - problema 1034, recursao ingenua x M
set output "../relatorio/figs/gp_1034_ingenuo.pdf"
set xlabel "Comprimento alvo M"
plot for [c in "A1 A2 A3 A4 A5"] sprintf("../resultados/csv/1034_ing_%s.csv", c) every ::1 using 1:3 with linespoints lw 2 title c
