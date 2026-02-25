num =1

while (num <= 10):
    print(num)
    num += 1
print('Laco encerrado !!')


nome = None

while True:
    print("Digite seu nome ou digite x para parar ")
    nome = input()
    if nome == 'x' or nome == 'X':
        break
    print(f'Bem-vindo, {nome}')
print('Ate logo !!')
