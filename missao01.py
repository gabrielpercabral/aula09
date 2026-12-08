turma = []
for i in range(2):
    turma.append({"nome": input("Digite o nome do aluno: ")})
    nota1 = float(input("Digite a primeira nota do aluno: "))
    nota2 = float(input("Digite a segunda nota do aluno: "))
    media = (nota1 + nota2) / 2
    turma[i]["media"] = media
    if media >= 7:
        turma[i]["status"] = "Aprovado"

    elif media > 5 and media < 7:
        turma[i]["status"] = "Recuperacao"

    else:
        turma[i]["status"] = "Reprovado"
print("\n")

# Printar separadamente o nome, a média e o status de cada aluno?
# 1.
for i in range(3):
    print(f"O nome do{i + 1}° aluno: {turma[i]["nome"]}"),
    print(f"O nome do{i + 1}° aluno: {turma[i]["media"]}")
    print(f"O nome do{i + 1}° aluno: {turma[i]["status"]}")