# excecoes e um objeto que representa um erro que ocorreu ao executar o programa
# bloacos try e except

def div (k,j):
    return round(k / j,2)

if __name__=='__main__':
    while True:    # LACO OU LOOP INFINITO
        try:
            n1 = int(input('Digite um numero: '))
            n2 = int(input('Digite um outro numero: '))
            break
        except ValueError:
            print(f'Ocorreu um erro ao ler o valor, tente novamente !!')

    try:
        r = div(n1 , n2)
    except ZeroDivisionError:
        print(f'Nao e posovel dividir por zero !')
    except:
        print(f'Algo deu errado,tente novamente !')
    else:
       print(f'Resultado : {r}')
    finally:
        print(f'Fim do calculo')
