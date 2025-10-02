print("Cadastro de Usuário\n")

id_usuario = input("Digite seu ID de usuário: ")
nome = input("Digite seu nome completo: ")
telefone = input("Digite seu telefone (apenas números): ")
email = input("Digite seu e-mail: ")
endereco = input("Digite seu endereço: ")
senha = input("Digite sua senha (apenas números): ")
tipo_usuario = input("Digite seu tipo de usuário (ex: admin, cliente, visitante): ")

# Exibindo os dados formatados
print("\n Dados do Usuário Cadastrado:")
print(f" ID: {id_usuario}")
print(f" Nome: {nome}")
print(f" Telefone: {telefone}")
print(f" E-mail: {email}")
print(f" Endereço: {endereco}")
print(f" Senha: {senha}")
print(f" Tipo de Usuário: {tipo_usuario}")
