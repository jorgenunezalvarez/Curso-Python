x = y = z = False
n1 = n2 = 0

print("Digite um numero: ")
n1 = int(input())

print("Digite outro numero: ")
n2 = int(input())

x = n1 == n2
print('Sao iguais? ', x, '\n')
      
z = n1 > n2
print(n1, 'e maior que',n2 ,'?',z, '\n')

y = n1 != n2
print('Sao diferente ?' + str(y),'\n')