print("Oi usuário")
meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "STALKEAR": "Investigar a vida de alguém online",
    "VDD": "abreviação da palavra verdade",
    "HATER": "pessoa que está constantemente criticando os outros",
    "BISCOITAR": "postar algo apenas para chamar a atenção",
    "VLW": "abreviação da palavra valeu",
}
for i in range(5):
    word = input("Digite uma palavra moderna que você não entende (escreva toda a palavra em letras maiúsculas): ")

    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("Essa palavra não está no dicionário.")
