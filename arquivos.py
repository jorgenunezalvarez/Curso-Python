# Manipulacao de arquivos
# Modo "r"  -> Read (leitura): abre o arquivo para leitura. Erro se não existir.
# Modo "w"  -> Write (escrita): cria ou sobrescreve o arquivo. Apaga conteúdo anterior.
# Modo "a"  -> Append (acréscimo): abre para adicionar conteúdo ao final. Mantém o existente.
# Modo "x"  -> Create (criação exclusiva): cria novo arquivo. Erro se já existir.
# Modo "r+" -> Read + Write: leitura e escrita no mesmo arquivo.
# Modo "w+" -> Write + Read: cria/sobrescreve e permite leitura.
# Modo "a+" -> Append + Read: adiciona ao final e permite leitura.

manipulador = open('arquivo.txt','r', encoding='utf-8')
print(f'usando o metodo  read():\n')
print(manipulador.read())
#--Metodo-readline-------------------------------------------
print(f'usando o metodo  readline():\n')
print(manipulador.readline())


try:
    manipulador = open('arquivo.txt','r',encoding='utf-8')
    for linha in manipulador:
        linha = linha.strip() # TIRA A QUEBRA DE LINHA
        print(linha)
except IOError:
    print(f'Nao foi possivel acessar o arquivo')
else:
    print('DEU CERTO !!!')
    manipulador.close()

#--- ACRESENTA NO  ARQUIVO-------------------------------------------
texto = 'Autor by JORGE NUNEZ'
try:
    manipulador = open('arquivo.txt','a', encoding='utf-8')
    manipulador.write(texto)
except IOError:
    print('Nao e possivel abrir o arquivo')
else:
    manipulador.close()

#--READLINES
frutas = ['ABACAXI\n','UVA\n','MELAO\n','MANZANA\n']
try:
    manipulador = open('frutas.dat','a', encoding='utf-8')
    manipulador.writelines(frutas)
except IOError:
    print('Nao e possivel abrir o arquivo')
else:
    manipulador.close()

try:
    manipulador = open('frutas.dat','a', encoding='utf-8')
    print(manipulador.read())
except IOError:
    print('Nao e possivel abrir o arquivo')
else:
    manipulador.close()


  

