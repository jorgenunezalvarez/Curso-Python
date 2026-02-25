# Trocar valores entre duas variaveis

var1 = 12
var2 = 24

var1 , var2 = var2 , var1 # troca de valores
print(f'Valor de VAR1 = {var1} e VAR2 = {var2}')

#----Operador Condicional Ternario-----------------------
var1 = 332
var2 = 24

menor_vlr = var1 if var1 < var2 else var2
print(f'O valor menor e: {menor_vlr}')

#------------Generator------------------------------

valores= {1,2,3,4,5,6,7,8}
quadrados = (item**2 for item in valores)
print(quadrados)
for vlr in quadrados:
    print(vlr)

#--------FUNCAO ENUMERATE-------------------
bebidas = ['cafe','refrigerante','suco','agua']
for i, item in enumerate(bebidas):
    print(f'indice: {i} Item: {item}')


temperaturas = [-30, -20, 4, 6, 20, -5,8,32,50,-55]
total = 0
for i,t in enumerate(temperaturas):
    if t > 0:
        total += 1
print(f'Ha {i} temperaturas negativas na amostra')

# ---- GERENCIAMENTO DO CONTEXTO WITH ------------------------
try:
    a = open('frutas.dat','r', encoding='utf-8')
    print(a.read())
except IOError:
    print('HOuve erro no  arquivo')
else:
    a.close()

with open('frutas.dat','r', encoding='utf-8') as x:
    for i in x:
        print(i,end='') # END para nao pular linha









