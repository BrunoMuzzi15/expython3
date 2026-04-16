cont = 0
soma = 0
quantidade = int(input("informe a quantidade de pessoas: "))
while cont < 2:
    idade = int(input("informe uma idade: "))
    soma += idade
    cont += 1

media = soma / 10
print(f'media das idades: {media:.2f}')