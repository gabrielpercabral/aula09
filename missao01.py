turma = []
for i in range(5):
    nota1 = float(input("Digite a primeira nota do aluno: "))
    nota2 = float(input("Digite a segunda nota do aluno: "))
    media = (nota1 + nota2) / 2

    if media >= 7:
        turma.append({"nome": input("Digite o nome do aluno: "),
                      "media": media,
                      "status": "Aprovado"})

    elif media > 5 and media < 7:
        turma.append({"nome": input("Digite o nome do aluno: "),
                      "media": media,
                      "status": "Recuperação"})

    else:
        turma.append({"nome": input("Digite o nome do aluno: "),
                      "media": media,
                      "status": "Reprovado"})

print(turma)

