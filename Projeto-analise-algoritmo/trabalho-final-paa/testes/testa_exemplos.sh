#!/bin/sh
# Confere as saidas de todos os programas C++ nos exemplos dos enunciados.
# Executar na raiz do projeto apos `make`.
E=instancias/exemplos; ok=0; falha=0
confere() { # $1 = descricao, $2 = saida obtida, $3 = arquivo esperado
  if [ "$2" = "$(cat "$3")" ]; then ok=$((ok+1)); echo "[OK]    $1"
  else falha=$((falha+1)); echo "[FALHA] $1"; fi
}
for p in forcabruta divisaoeconquista ciclos; do
  confere "1088 $p" "$(./bin/1088_$p < $E/1088.in)" $E/1088.out
done
for p in bruta quadratica gulosa; do for c in a b; do
  confere "2095 $p ($c)" "$(./bin/2095_$p < $E/2095_$c.in)" $E/2095_$c.out
done; done
for p in Guloso PD PDLimitada; do
  confere "1034 $p" "$(./bin/1034_$p < $E/1034.in)" $E/1034.out
done
echo "1034 Ingenuo: omitido nos exemplos (M = 100 e 103 levam horas a dias; ver relatorio)"
echo "Resumo: $ok OK, $falha falha(s)"
