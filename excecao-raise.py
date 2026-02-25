from math import sqrt

if __name__=='__main__':
    try:
        num = int(input('Digite um numero positivo:'))
        if num < 0:
            raise ArithmeticError
    except ArithmeticError:
        print(f'Foi informado umnumero negativo')
    else:
        print(f'A raiz quadrada de {num} e {sqrt(num)}')
    finally:
        print('Fim de calculo')

#-----------------------------------------------------------------

from math import sqrt

class NumeroNegativoError(Exception):
    def __init__(self):
        pass

if __name__=='__main__':
    try:
        num = int(input('Digite um numero positivo:'))
        if num < 0:
            raise NumeroNegativoError
    except NumeroNegativoError:
        print(f'Foi informado umnumero negativo')
    else:
        print(f'A raiz quadrada de {num} e {sqrt(num)}')
    finally:
        print('Fim de calculo')