import random

secret = random.randint(1, 100)
tentativas = 0

while True:
    palpite = int(input("Devine o número (1-100): "))
    tentativas += 1

    if palpite < secret:
        print("Maior!")
    elif palpite > secret:
        print("Menor!")
    else:
        print("Acertou em", tentativas, "tentativas!")
        break