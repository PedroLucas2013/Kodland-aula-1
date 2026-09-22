import random
caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
comprimento = int(input("Qual o comprimento da senha? "))
senha = ""
for i in range(comprimento):
    senha += random.choice(caracteres)
print(senha)
