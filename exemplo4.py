#solicitar a idade de N pessoas e calcular a media das idades
#finalizar a entrada de dados quando o usuario indicar uma idade negativa

soma = 0
cont = 0  # Inicializar a variável cont

while True:
    idade = int(input("informe a idade: "))

    if idade < 0:
        break

    soma += idade
    cont += 1

media = soma / cont
print(f"Média das idades: {media}")
