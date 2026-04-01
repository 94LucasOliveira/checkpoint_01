'''
1° CHECKPOINT: Jogo de Adivinhação Interativo
- 1. O computador vai pensar em número de 01 a 100.
- 2. O usuário terá que adivinhar qual é esse número.
- 3. A cada erro, o jogo da uma dica: Diz SE o n° secreto é MAIOR ou MENOR.
- 4. O jogo continua até o usuário acertar.
- 5. No final, mostra quantas tentativas o usuário precisou.
'''
import random

tentativas = 0
n_secreto = random.randint(1, 100)

print("--- Jogo de Adivinhação Interativo ---")
print("O computador pensou em um número de 1 a 100. Tente adivinhar!")

while True:
    palpite = int(input("Dê o seu palpite para acertar o n° secreto: "))
    tentativas  += 1

    if palpite == n_secreto:
        print(f"O numero sorteado foi {n_secreto}")
        print(f"Parabéns, você precisou de {tentativas} para acertar.")
        break
    
    elif palpite < n_secreto:
        print("Dica: O n° secreto é MAIOR.")

    elif palpite > n_secreto:
        print("Dica: O n° secreto é MENOR.")