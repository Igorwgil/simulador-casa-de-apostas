from random import randint, uniform
import os
import subprocess

def gerar_valor_aposta_jogador():
    aposta_gerada_jogador = round(uniform(0.89, 10.51), 2)
    return aposta_gerada_jogador

def gerar_valor_aposta_casa(proposta_jogador):
    aposta_gerada_casa = proposta_jogador - (proposta_jogador * 0.05)
    return aposta_gerada_casa

def limpa_tela():
    os.system('cls')

def cara_ou_coroa():
    lado_que_caiu = randint(0,1)
    return lado_que_caiu

def jogar_moeda(): #Verificar como funciona no manual
    jogada = randint(0,1)
    if jogada == 0:
        print('Cara')
    else:
        print('Coroa')
    return jogada
    
def fazer_pagamento(salario, valor_casa):
    salario += valor_casa 
    return salario

def descontar(salario, valor_apostado_jogador):
    salario -= valor_apostado_jogador
    return salario

def gerar_automaticamente():
    caminho = r'C:\Users\igord\OneDrive\Área de Trabalho\dona_bet\automatico.py'
    subprocess.run(['python', caminho], check=True)

def gerar_manualmente():
    caminho = r'C:\Users\igord\OneDrive\Área de Trabalho\dona_bet\manual.py'
    subprocess.run(['python', caminho], check=True)