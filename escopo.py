# Escopo GLOBAL e LOCAL
var_global = "Curso completode Python"

def descreve_texto():
    var_local = "JORGE NUNEZ"
    print(f'Variavel Global: {var_global}')
    print(f'Variavel Local: {var_local}')

if __name__=='__main__':
    print(f'Executar funcao escreve_texto()')
    descreve_texto()

    print('Tentar acessar as variaveis diretamente')
    print(f'Variavel Global: {var_global}')
    #print(f'Variavel Local: {var_local}') # Esta variavel e local e nao esta declarada, ela so e acessivel dentro da funcao.

#------------------------------------------------------------------------------------------------------

var_global = "Curso completode Python"

def descreve_texto():
#   global var_global , aqui vc esta declarando que e uma variavel glonal e vamos atribuir um novo valor
    var_local = "JORGE NUNEZ"
    var_global = "Banco  DB2 "
    print(f'Variavel Global: {var_global}')
    print(f'Variavel Local: {var_local}')

if __name__=='__main__':
    print(f'Executar funcao escreve_texto()')
    descreve_texto()

    print('Tentar acessar as variaveis diretamente')
    print(f'Variavel Global: {var_global}')

