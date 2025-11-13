from functions.untils import gerar_valor_aposta_jogador, limpa_tela, fazer_pagamento, descontar, gerar_valor_aposta_casa, cara_ou_coroa
from random import randint

saldo_jogador = 1518
saldo_jogador_formatacao = saldo_jogador
contador_vitorias = 0
contador_derrotas = 0

while True:
    try:
        jogadas = int(input('Quantas jogadas simular? '))
        if jogadas <= 0:
            print('Apenas números maiores de 0.')
        else:
            break
    except ValueError:
        print('Digite um valor válido. Apenas números inteiros.')

apuracao_de_jogo = [0] * jogadas

for i in range(jogadas):
    partida = {

    }

    aposta_jogador = gerar_valor_aposta_jogador() 
    partida["Aposta do jogador"] = aposta_jogador

    aposta_casa = gerar_valor_aposta_casa(aposta_jogador) #virar uma funçao
    partida["Aposta do casa"] = aposta_casa

    face_moeda_jogador = 0
    partida["face moeda jogador"] = face_moeda_jogador #POSTERIORMENTE PODE SER RETIRADO

    resultado = cara_ou_coroa()
    partida["resultado"] = resultado

    if resultado == face_moeda_jogador:
        vencedor = "Jogador"
        partida["vencedor"] = vencedor

        saldo_jogador = fazer_pagamento(saldo_jogador, aposta_casa)
        partida["saldo jogador"] = saldo_jogador

        contador_vitorias += 1  
        
    else:
        vencedor = "Casa"
        partida["vencedor"] = vencedor

        saldo_jogador = descontar(saldo_jogador, aposta_jogador)
        partida["saldo jogador"] = saldo_jogador

        contador_derrotas += 1 
        #Inserir informação que a casa ganhou

    apuracao_de_jogo[i] = partida 

print('Saldo inicial jogador: ', saldo_jogador_formatacao)       
print('Vitórias do jogador:', contador_vitorias)
print('Derrotas do jogador: ', contador_derrotas)
print('Saldo final jogador: ', round(saldo_jogador, 2))

print('Detalhamento:')

while True:
    try:
        mostrar = input('Mostar histórico de jogadas? [s] / [n] ').lower()
        if mostrar == 's' or mostrar == 'n':
            break
        else:
            print('Valor inválido. Mostar histórico de jogadas? [s] / [n] ')
    except ValueError:
        print('Valor inválido. Mostar histórico de jogadas? [s] / [n] ')

if mostrar == 's':
    for lista in range(len(apuracao_de_jogo)):
        print(f'{lista + 1}: ',apuracao_de_jogo[lista])
else:
    print('=== P R O G R A M A  F I N A L I Z A D O ===')

#Criar a função que faz a aposta da casa
#Inserir a função de precisão decimal
#Organizar o código
#tranformar a apuração em PDF
#criar o visual