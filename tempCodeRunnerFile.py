
import os
os.chdir('C:\\Pasta')
padrao_nome = input('Qual o padrao de nome a ser usado, sem a extencao')
for contador,arq in enumerate(os.listdir()):
    if os.path.isfile(arq):
        nome_arq, exten_arq = os.path.splitext(arq)
        nome_arq = padrao_nome + ' ' + str(contador)
        nome_novo = f'{nome_arq} + {exten_arq}'
        os.rename(arq, nome_novo)

    print(f'Arquivos renomeados')