# usuario = input("Digite seu nome: ")
# senha = int(input("Digite sua senha: "))
# if usuario == "admin" and senha == 1234:
#     print(f"bem vindo {usuario}!")
#     idade = int(input("Digite sua idade: "))
#     match idade :
#      case 18:
#        print("Você é maior de idade") 
#      case 17:
#        print("Você é menor de idade")
#      case _:
#        print("Idade não reconhecida")
# else:
#   if usuario != "admin":
#         print("usuario incorreto!")
#   elif senha  != 1234:
#         print("senha incorreta!")
#   else:
#       print("usuario e senha incorretos!")

usuario = input("Digite seu nome: ")
senha = int(input("Digite sua senha: "))
print(f"bem vindo {usuario}!"if usuario == "admin" and senha == 1234 else "usuario ou senha incorretos!")