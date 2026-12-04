
#Força bruta:
jogadores = ["Marcelo", "Carlos"]

while True:
    num = list(map(int, input().split()))
    if num[0] == 0:
        break

    i = 1
    jogador_atual = "Carlos"
    flag = 0

    while i < num[0]:
        trocou = False
        for j in range(1, num[0]):
            if num[j] > num[j + 1]:
                num[j + 1], num[j] = num[j], num[j + 1]
                jogador_atual = jogadores[flag]
                flag = 1 - flag
                trocou = True
        if not trocou:
            break
        i = i + 1

    print(jogador_atual)