from random import randint
from functions.untils import jogar_moeda, fazer_pagamento, limpa_tela

saldo_jogador = 1518

#valor da aposta do jogador

while True:
    limpa_tela()

    print('==== V A M O S  C O M E Ç A R ====')

    print()

    while True:
        try:
            aposta_jogador = float(input('Digite quanto você quer apostar: '))
            break
        except ValueError:
            print('Valor inválido. Digite apenas números.')
        except:
            print('Erro inesperado. Digite apenas números.')

    print()

    aposta_casa = aposta_jogador - (aposta_jogador * 0.05)
    lucro_jogador = aposta_casa + aposta_jogador

    print('Sua aposta: R$', round(aposta_jogador, 2))

    print(f'Possibilidade de lucro: R$ {round(lucro_jogador, 2)}')

    print()

    while True:
        try:
            print('ESCOLHA CARA OU COROA')
            face_moeda_jogador = int(input('[1] cara\n[2] coroa '))
            if face_moeda_jogador == 1 or face_moeda_jogador == 2:
                break
            else:
                print('Valor inválido.')
                print('Digite [1] para cara ou [2] para coroa.')
        except ValueError:
            print('Valor inválido. Digite apenas números.')
        except:
            print('Erro inesperado. Digite apenas números.')

    print()

    jogada = randint(1,2)
    if jogada == 1:
        print('Cara')
    else:
        print('Coroa')

    if jogada == face_moeda_jogador:
        print('VOCÊ VENCEU. PARABÉNS!')
        print('Saldo: ', round(aposta_casa, 2))
        saldo_jogador = fazer_pagamento(saldo_jogador, aposta_casa)
    else:
        print('Você perdeu. Tente novamente. Só vence quem joga!')
        saldo_jogador -= aposta_jogador

    print()

    print('Saldo atual: R$', round(saldo_jogador, 2))

    print()

    try:
        continuar_jogando = int(input('[1] continuar jogando ou [2] Parar. ')) 

        if continuar_jogando < 1 or continuar_jogando > 2:
            print('Valor inválido. [1] continuar jogando ou [2] Parar. ') 
        else:
            if continuar_jogando == 2:
                print()
                print('=== P R O G R A M A  F I N A L I Z A D O ===')
                print()
                break #Se não executado o programa continua em loop.
    except ValueError:
            print('Valor inválido. [1] continuar jogando ou [2] Parar ')
    except:
            print('Erro inesperado. [1] continuar jogando ou [2] Parar.')