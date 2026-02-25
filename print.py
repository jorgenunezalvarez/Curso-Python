# SINTAXE:
# print (objeto, argumento)

nome = "JORGE NUNEZ"
print("Canal Python - ",nome)

nome2 = input("Digite seu nome: ")
print('Ola '+ nome2 + ', Bem vindo' )

print('Imprime e pula de linha')
print('Imprime e continua na linha ', end='') # o argumento END cancela o pulo da linha
print('Continuo na mesma linha')


nome3 = 'MARIA'
idade3 = 50
msg_formatada = 'Seu nome e {0}, e tem {1} anos de idade '.format(nome3,idade3)
print(msg_formatada)

nome4 = "JONAS"
peso4 = 75.50
msg = f'Meu nome é {nome4} e tenho {peso4} kilos'
print(msg)

a= 5
b = 10
result = f'Qual a soma de {a} mais {b}, resultado {a+b}'
print(result)

valor = 15.4347655
print(f'o valor e {valor}')
print(f'o valor e {valor:.2f}')

nome5 = 'JOAO'
idade5 = 32
print(f'meu nome {nome5}\ttenho {idade5}')