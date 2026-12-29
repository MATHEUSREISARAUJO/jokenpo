#Pedra, papel e tesoura

import random

jogadas_disponiveis = ["pedra", "papel", "tesoura"]
pontuacao_inicial = 0
print(f"Sua pontuação inicial é de: {pontuacao_inicial}")

escolha_jogador = input("Pedra, Papel ou Tesoura ") .lower()
escolha_computador = random.choice(jogadas_disponiveis)
print (" Você escolheu: ", escolha_jogador )
print ( " Computador escolheu: ", escolha_computador )

if escolha_jogador == "pedra" and escolha_computador == "tesoura":
    print(f"Jogador venceu , pontuacao_inicial: {pontuacao_inicial}")
    pontuacao_inicial += 10
elif escolha_jogador =="pedra" and escolha_computador == "pedra":
    print(" Empate, joguem novamente")
elif escolha_jogador == "pedra" and escolha_computador == "papel":
    print(f"Você acabou de perder deseja jogar novamente? ", escolha_jogador)
