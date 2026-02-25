# MODULARIZACAO, Reuso de CODIGO, Legibilidade

def mensagem():
    print('NUNEZ CUSO DE TI')
    print('by autor desconhecido')

mensagem()

# funcao com argumento

def soma(a, b):
    print(a+b)
soma(12, 4)

def mult(x, y):
    return x * y
a = 5
b = 8
c = mult(a,b)
print(f'O valor doproduto {a} e {b} é igual a {c}')


def div(d, e):
    if d !=0:
        return d / e
    else:
        return 'impossivelde dividir por ro !!'
    

if __name__ == '__main__': # Separa a area das funcoes, do proprio programa em si, para organizar

    a = int(input('Digite um numero: '))
    b = int(input('Digite outro numero: '))
    r = div(a,b)
    print(f'{a} divido por {b} e igual a {r}')


def quadrado(val):
        quadrados = [] # vai receber umalista de valores
        for i in val:
            quadrados.append(i ** 2)
        return quadrados
if __name__=='__main__':
    valores = [2,4,5,6,7,8]
    resultados = quadrado(valores)
    for g in resultados:
        print(g)


def contar(num=11,caracter='+'): # SE NAO ASSOCIAR UM VALOR NA VARIAVEL, ELE TEM UM VALOR PADRAO
    for i in range(1,num):
        print(caracter)


if __name__=='__main__':
   contar(num=12,caracter='f')
   contar(12,'f') #se informar os valores na ordem, nao e necessario declarar a string

x = 5
y = 7
z = 4
def soma_mult(a, b, c = 0):
    if c == 0:
        return a + b
    else:
        return a + b + c

if __name__=='__main__':
    res = soma_mult(x, y, z)
    print(res)
