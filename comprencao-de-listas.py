numeros = [1,2,3,4,5,6,7,8,9]

quadrados = list(map(lambda num: num **2,numeros)) #  valor de cada numero da lista elevado ao quadrado
print(quadrados)

#----------------------------------------------------

numeros = [1,2,3,4,5,6,7,8,9]

quadrados = [num **2 for num in numeros] # elevar a variavel NUM ao quadrado, para cada NUM dentro de variavel NUMEROS
print(quadrados)

#-----Criar uma lista de numeros pares 0 a 10 -------------------
pares = [num for num in range(0,11) if num % 2 == 0] # COMPRENCAO DE LISTA 
print(pares)

#-------Quantidade de vogais-------------------
frase = 'A logica e apenas o principio da sabedoria, nao e o fim'
vogais = ['A','e','i','o','u']

lista_vogais = [v for v in frase if v in vogais]
print(f'a frase possui {len(lista_vogais)} vogais')

#-------- Distributiva entre valores de 2 lista------------------------
distributiva = [k * m for k in [1,2,3] for m in [10,15,20]]
print(distributiva)

