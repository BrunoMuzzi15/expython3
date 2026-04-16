#ex1 Escreva um algoritmo que exibe os números inteiros de 1 a 20

cont = 1

while cont <= 20:
    print(cont)
    cont += 1

#ex2 Escreva um algoritmo que solicite a idade de 10 pessoas e informe a quantidade de
# pessoas com idade inferior a 18 anos.

cont = 0
i = 0

while i < 10:
    idade = int(input("Informe a idade: "))

    if idade < 18:
        cont += 1

    i += 1

print(f"Quantidade de pessoas com idade inferior a 18 anos: {cont}")

#ex3 Solicite vários números ao usuário (até que ele digite o número zero) e
# informe o somatório dos números digitados.

soma = 0
cont = 0

while True:
    numero = int(input("Digite um número (0 para sair): "))

    if numero == 0:
        break

    soma += numero
    cont += 1

print(f"Somatório dos números digitados: {soma}")
print(f"Quantidade de números digitados: {cont}")

#ex4 Faça um algoritmo que solicite N números e calcule a média dos números pares
# e a média dos números ímpares (o valor de N deve ser solicitado ao usuário no
# início do programa).

n = int(input("Informe a quantidade de números: "))

cont = 0

soma_pares = 0
cont_pares = 2

soma_impares = 0
cont_impares = 2

while cont < n:
    numero = int(input("Informe um número: "))

    if numero % 2 == 0:
        soma_pares += numero
        cont_pares += 1
    else:
        soma_impares += numero
        cont_impares += 1

    cont += 1

if cont_pares > 0:
    media_pares = soma_pares / cont_pares
    print(f"Média dos pares: {media_pares:.2f}")
else:
    print("Não foram informados números pares.")

if cont_impares > 0:
    media_impares = soma_impares / cont_impares
    print(f"Média dos ímpares: {media_impares:.2f}")
else:
    print("Não foram informados números ímpares.")

#ex5 Solicite dois números diferentes ao usuário (caso os números sejam iguais, o
# algoritmo deve solicitar os números novamente) e informe a soma entre os números.



while cont:
        print(f"Digite o primeiro numero: ")


        print(f"Digite o segundo numero: ")


if 1 == 2:
        print(f"Os numeros devem ser diferentes! Tente novamente")







#ex6 Escreva um algoritmo que solicite 10 números e informe qual foi o menor número
#digitado.

cont = 0
i = 0

while cont < 10:
     n = int(input("Informe 10 numeros: "))

