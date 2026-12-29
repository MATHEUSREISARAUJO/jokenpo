#Pedra, papel e tesoura

import random

Pedra_jogada = "Pedra"
Tesoura_jogada = "Tesoura"
Papel_jogada = "Papel"
Jogadas_disponiveis = ["Pedra", "Papel", "Tesoura"]

escolha_jogador = input("Pedra, Papel ou Tesoura ") .lower()
escolha_computador = random.choice(Jogadas_disponiveis)
print (" Você escolheu: ", escolha_jogador )
print ( " Computador escolheu: ", escolha_computador )

if escolha_jogador == "Pedra" and escolha_computador == "Tesoura":
    print(" Jogador venceu ")
elif escolha_jogador =="Pedra" and escolha_computador == "Pedra":
    print(" Empate, joguem novamente")
elif escolha_jogador == "Pedra" and escolha_computador == "Papel":
    print(f"Você acabou de perder deseja jogar novamente? ", escolha_jogador)
