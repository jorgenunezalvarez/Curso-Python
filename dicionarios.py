elementos = {
    'Z' : 3,
    'nome':'litio',
    'grupo':'Metais Alcalinos',
    'densidade': 0.534,
}

print(f'Elemento:  {elementos['nome']}')
print(f'Densidade:  {elementos['densidade']}')
print(f'o Dicionario possui {len(elementos)} elementos')

# Atualizar valor do dicionario
elementos ['grupo'] = 'METAIS'
print(elementos)

# Adicionar uma entrada
elementos ['periodo'] = 1
print(elementos)

# Deletar uma  entrada
del elementos ['periodo']
print(elementos)

# Deletar o dicionario
elementos.clear()
print(elementos)

elemento2 = {
    'Z' : 3,
    'nome':'litio',
    'grupo':'Metais Alcalinos',
    'densidade': 0.534,
}
print(elemento2.items()) # TRAZ A ESTRUTURA DO DICIONARIO

for i in elemento2: # traz somente chave do dicionario
    print(i)
for i in elemento2.items():# traz todos os itens da informacao (lista, tuplas, chave , valor)
    print(i)
for i in elemento2.keys():# traz somente chave do dicionario
    print(i)
for i in elemento2.values():# traz somente os valores do dicionario
    print(i)
for i , j in elemento2.items():# TRAZ item 1 e item 2 
    print(f'{i}: {j}')

    