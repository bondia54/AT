import random
print('tente adivinhar o número de 1 a 100')

numeroSecr = random.randint(1, 100)
tentativas = 0
acertou = False

while not acertou:
    chute = int(input('digite um número: '))
    tentativas += 1

    if chute == numeroSecr:
        print(F'você acertou em {tentativas} tentativas')
        acertou = True
    else:
        print('Tente Novamente!! ')
        print(F'você já tentou {tentativas} vezes!')

        if chute > numeroSecr:
            print('Chuta mais baixo')
        else:
            print('Chuta mais alto')

