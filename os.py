# ESTE CODIGO DEVE SER EXECUTADO NOTERMINAL 
import os
#-----Cria uma estrutura de diretorios -----------------
pasta_pai = os.getcwd()
nova_pasta = 'America\\Brasi\Ilhabela'
caminho = os.path.join(pasta_pai , nova_pasta)
print(caminho)

os.makedirs(caminho)

# ------ VErificar-a-existencia-de-um-caminho----------
os.path.exists('c:\\Test')

#--------Verifica--se--e--arquivo--ou--pasta-----------
os.path.isdir('C:\\Teste')

os.path.isfile('C:\\Teste')
#------------------------------------------------------
os.remove('c:\\arquivo.txt')
#------------------------------------------------------
os.rmdir.isfile('C:\\Teste')

#-----ALTERAR TODOS  OS NOMES DOS ARQUIVOS-------------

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





