contatos = {
    "João": "99999-1111",
    "Maria": "98888-2222"
}

contatos["Pedro"] = "97777-3333"

del contatos["Maria"]

contatos["João"] = "99999-5555"

nome = input("Digite um nome para procurar: ")

if nome in contatos:
    print("Contato encontrado:", contatos[nome])
else:
    print("Contato não encontrado")

print("Lista de contatos:")
print(contatos)