# validaçao de entrada do usuario
# solicitar a nota de um aluno

nota = float(input("informe a nota: "))
while nota < 0 or nota > 10:
    nota = float(input("nota invalida digite novamente: "))

print(f"a nota informada foi {nota}")


