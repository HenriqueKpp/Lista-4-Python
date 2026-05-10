
palavras = ["amor", "roma", "mora", "carro", "orça", "orca", "arco"]

anagramas = {}

for palavra in palavras:

    chave = tuple(sorted(palavra))

    if chave not in anagramas:
        anagramas[chave] = []

    anagramas[chave].append(palavra)

for chave in anagramas:
    print(chave, ":", anagramas[chave])