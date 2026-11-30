alunos = {
    "João": [8, 7, 9],
    "Maria": [6, 8, 7],
    "Pedro": [9, 10, 8],
    "Ana": [5, 6, 7]
}

for nome, notas in alunos.items():
    media = sum(notas) / len(notas)

    print(nome, "- Média:", media)

    if media > 7:
        print("Aluno com média acima de 7")