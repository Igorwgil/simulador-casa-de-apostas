from functions.untils import gerar_automaticamente, gerar_manualmente

opcao = int(input('[1] Jogar menualmente\n[2] Gerar jogos automaticamente '))

match opcao:
    case 1:
        gerar_manualmente()
    case 2: 
        gerar_automaticamente()