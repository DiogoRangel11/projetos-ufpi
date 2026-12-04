#Divisão e Conquista
def divisao_conquista(lista):
    if len(lista) <= 1:
        return lista, 0

    meio = len(lista) // 2
    esquerda, inv_esq = divisao_conquista(lista[:meio])
    direita, inv_dir = divisao_conquista(lista[meio:])

    resultado = []
    inversoes = inv_esq + inv_dir
    i = j = 0
    tam_esq = len(esquerda)

    while i < tam_esq and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            inversoes += (tam_esq - i)
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado, inversoes


def main():
    while True:
        num = list(map(int, input().split()))
        if not num or num[0] == 0:
            break

        sequencia = num[1:]
        _, total_inversoes = divisao_conquista(sequencia)

        if total_inversoes % 2 == 1:
            print("Marcelo")
        else:
            print("Carlos")


if __name__ == "__main__":
    main()
