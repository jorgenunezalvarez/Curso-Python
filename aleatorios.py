import random

for i in range(5):
        n = random.randint(1,60)
        print(f'valor e: {n}')

import random
valor = random.random()
print(round(valor,2)) # ROUND especifica o numero de casas decimais


import random
valor = random.uniform(1,10)
print(f'Valor e : {round(valor,3)}')

import random   # Sorteianumeros dentro de umalista
L = [1,2,3,4,5,6,7,8,9,5,6,734,21,65,77] 
n = random.choice(L)
print(f'Numero escolhido : {n}')

import random
L = [1,2,3,4,5,6,7,8,9,5,6,734,21,65,77] 
n = random.sample(L,3) # escolhe 3 numeros aleatorios da lista
print(f'Numeros escolhidos: {n}')


import random
L = [1,2,3,4,5,6,7,8,9,5,6,734,21,65,77] 
print(f'Lista original: {L}\n')
n = random.shuffle(L)
print(f'Lista embaralhada: {L}') # NAO entendi pq ele nao guardou em "n"
