#criando dicionario
meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online", "VDD": "abreviação de verdade", "VLW": "pessoa que está constantemente criticando os outros", "BISCOITAR": "postar algo apenas para chamar atenção", "KKKK": "isso é uma risada se vc n sabia tu é muito burro"}

#saudações
print("Bem vindo ao dicio-net se vc está aqui vc é burro. Parabéns!")

#entrada de texto
word = input("Digite uma palavra moderna que você não entende (escreva toda a palavra em letras maiúsculas): ")

#verificação
if word in meme_dict.keys():
    # O que devemos fazer se a palavra for encontrada?
    print(meme_dict[word])
else:
    # O que devemos fazer se a palavra não for encontrada?
    print("Palavra n encontrada. Assistencia técnica recomenda que vc vá descobrir seu significado por conta própria seu preguiçoso!")
