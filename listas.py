# Lista representa uma sequencia de de valores
# Sintaxe : nome_lista = [valores]

notas = [2 , 5, 6, 7,9]
print(notas)

n1 = [2,4,6,7,9,12]
n2 = [1,3,5,8,11]
valores = n1 + n2
print(valores)

print(valores[3]) # acessar o 4 item da lista, a contagem comeca com o valor 0
print(valores[2:4])# apartir do 3 item da lista, page os 4 primeiros valores
print(len(valores))# quatidade de valores da lista
print(sorted(valores))# colocaos os valores em ordem crescente
print(sorted(valores, reverse=True))# colocaos os valores em ordem decrescente
print(sum(valores))# soma os valores da lista
print(min(valores))# mostra o menor  valor da lista
print(max(valores))# mostra o maior  valor da lista

valores.append(15)# acrescenta o numero 15 no final da lista
print(valores)
valores.pop()# retira o ultimo numero da lista
print(valores)
valores.pop(4)# retira o numero da posicao 5
print(valores)
valores.insert(3,31)# insert(posicao,valor)
print(valores)
print(31 in  valores)# o valor 31 esta na lista, resposta: TRUE ou  FALSE

planetas = ["mercurio","venus","saturno","urano","netuno"]
for  planeta in planetas:
    print(planeta)

bebidas = []
for i in range(5):
    print(f'Digite uma bebida:')
    bebida = input()
    bebidas.append(bebida)#acrescenta uma bebida  na lista existente

bebidas.sort()# ordena a lista
print(f'\n Bebidas escolhidas :')
for bebida in bebidas:
    print(bebida)
print('SAUDE !!!  SALUD !!!')

