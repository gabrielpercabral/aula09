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

"""
Em um 'for i in range(x)' estático normal o contador fará literalmente uma contagem começando
do 0 para 1, para 2, etc., e assumindo o valor deste número. Por exemplo: o primeiro loop
o contador está em 0, logo o valor da variável contador i será 0.
"""
# 1.
for i in range(3):
    print(f"O nome do{i + 1}° aluno: {turma[i]["nome"]}"),
    print(f"O nome do{i + 1}° aluno: {turma[i]["media"]}")
    print(f"O nome do{i + 1}° aluno: {turma[i]["status"]}")

"""
Neste caso o 'for' será para contar a quantidade de itens dentro do objeto 'turma'(ou seja,
contar cada dicionário dentro da lista da turma) e neste caso o contador 'aluno' assumirá o valor
de cada item do objeto lista.
Por exemplo: No primeiro loop, o contador 'aluno' assumirá o valor do primeiro item(dicionário) da lista.
"""
# 2.
for aluno in turma:
    print(f"Nome do aluno: {aluno["nome"]}")
    print(f"Media do aluno: {aluno["media"]}")
    print(f"Status final do aluno: {aluno["status"]}")