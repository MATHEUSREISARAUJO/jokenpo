#jokenpô
import random

jogadas_disponiveis = ["pedra", "papel", "tesoura"]
pontuacao_inicial = 0
print(f"Sua pontuação inicial é de: {pontuacao_inicial}")

continuar = "s"

while continuar == "s":
    escolha_jogador = input("Pedra, Papel ou Tesoura ") .lower()
    escolha_computador = random.choice(jogadas_disponiveis)
    print (" Você escolheu: ", escolha_jogador )
    print ( " Computador escolheu: ", escolha_computador )

    if escolha_jogador == escolha_computador:
        print("Empate, joguem novamente")
    elif (escolha_jogador == "pedra" and escolha_computador == "tesoura") or \
         (escolha_jogador == "papel" and escolha_computador == "pedra") or \
         (escolha_jogador == "tesoura" and escolha_computador == "papel"):
        pontuacao_inicial += 10
        print(f"Jogador venceu! Pontuação: {pontuacao_inicial}")
    else:
        print("Você acabou de perder ")

    continuar = input("Continuar jogando (s/n)? ").lower()
    
print(f"Sua pontuação total é: {pontuacao_inicial}")
