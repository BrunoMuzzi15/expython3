while True:
    print('1 - Soma')
    print('2 - Subtração')
    print('3 - Multiplicação')
    print('4 - Divisão')
    print('5 - Sair')
    opcao = int(input("Escolha uma das opções acima: "))

    match opcao:
        case 1 | 2 | 3 | 4:
            a = float(input("Informe o primeiro numero: "))
            b = float(input("Informe o segundo numero: "))

    match opcao:
        case 1:
            print(f'Resultado da Soma: {a + b}')
        case 2:
            print(f'Resultado da Subtração: {a - b}')
        case 3:
            print(f'Resultado da Multiplicação: {a * b}')
        case 4:
            match b:
                case 0:
                    print('ERRO: Não é possível dividir por zero')
                case _:
                    print(f'Resultado da Divisão: {a / b}')
        case 5:
            print("Programa finalizado")
            break
        case _:
            print("ERRO: Opção inválida")