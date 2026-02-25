# FUNCAO LAMBDA (ANONIMAS)
# SINTAXE
# lambda argumentos: expressao

quadrado = lambda x: x**2

for i in range(1,11):
        print(quadrado(i))

#-------Verifica se umnumero e par TRUE or FALSE------

par = lambda x: x%2 == 0
print(par(9))

#-----Converter Farenhit em Celsius---------------------

f_C = lambda f: (f - 32) * 5/9  
print(f_C(32))

#--------Funcao map()-----------------------------------
#----- map(funcao, iteravel)----------------------------
num = [2,4,6,8,9,33]
dobro = list(map(lambda x: x * 2, num))
print(dobro)

#-------------------------------------------------------

palavras = ['Curso', 'de', 'Python', 'internet']
maiusculas = list(map(str.upper,palavras))
print(maiusculas)

#-----------Funcao filter()-----------------------------
#-----------filter(funcao, sequencia)--------------------
def numeros_pares(n):
        return n % 2 == 0

numeros = [1,1,1,2,2,2,2,3,3,3,3,4,4,5,6,7,8,9,9]

num_par = list(filter(numeros_pares, numeros)) # extrai os pares
print(num_par)

#--------------------------------------------------------

numeros = [1,1,1,2,2,2,2,3,3,3,3,4,4,5,6,7,8,9,9]
num_impar = list(filter(lambda x: x % 2 != 0, numeros))
print(num_impar)

#-------------Funcao reduce()------------------------------------
#------------reduce(funcao, sequencia, valor_inicial)------------

from functools import reduce

def mult(x, y):
        return x * y

numeros = [1,2,3,4,5,6,7]
total = reduce(mult, numeros)
print(total)

#---Soma cumulativa-dos-quadrados-usand-expressao-lambda--------------

from functools import reduce
numeros = [1,2,3,4,5]
total = reduce(lambda x , y : x **2  + y **2, numeros)
print(total) 









