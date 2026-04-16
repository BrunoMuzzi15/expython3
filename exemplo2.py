# soliçitar 10 numeros e contar a quantidade de numeros pares

cont = 0        #variavel contadora
cont_pares = 0  #variavel contadora
while cont < 10:
    numero = int(input("numero: "))
    if numero % 2 == 0:
        cont_pares +=1
    cont += 1