nome = 'JORGE'
letra = nome[2]
print(letra)
print(len(nome))
#-------------------------------------------------------------------------------------------

# CONTATENACAO DE STRING

nome = 'CURSO DE IOT'
autor = 'JORGE NUNEZ'
print(nome + ' com ' + autor)

#-----------------------------------------------------------------------------------------
frase = 'vamos aprender Python hoje'
palavras = frase.split() # ELE guarda cada palavra numa posicao
print(palavras[2])# mostra a palavra naposicao 2 da frase
for palavra in palavras:
    print(palavra)
for b in frase:
    print(b)
#-----------------------------------------------------------------------------------------

frase = 'vamos aprender Python hoje'
print(frase[2:12])

#-----------------------------------------------------------------------------------------

# FIND procura a informacao desejada na variavel
email = input('Difite seu email:')
arroba = email.find('@') # vai procurar a posicao do @, guardou a posicao na variavel arroba, valor "5"
print(arroba) 
usuario = email[0:arroba]# Guarda o valor da variavel email do inicio "0" ate a posicao do arroba "5"
site = email[arroba+1:]# Guarda o valor da variavel email do inicio "6" ate o final ":"
print(usuario)
print(site)

#------------------------------------------------------------------------------------------

produtos = 'bicarbonato de potácio e óxido de ferro'
print('sodio' in produtos)
print('bicarbonato' in produtos)
print('bicarbonato' not in produtos)

#---------------------------------------------------------------------------------------------

palavra = 'PARANAPIACABA'
result = palavra.find('NAPI')# retorna a posicao inicial  da palavra procurada
print(result)

#----------------------------------------------------------------------------------------------------

objeto_celestial = 'Galaxia EspiRal M31'
print(objeto_celestial)
print(objeto_celestial.upper())# exibe tudo em maiscula
print(objeto_celestial.lower())# exibe tudo em minuscula
print(objeto_celestial.capitalize())# exibe so a 1a. letra  em maiuscula
print(objeto_celestial.title())# exibe a 1a. letra de cada palavra em maiuscula

#------------------------------------------------------------------------------------------------------

elemento_quimico = 'Cloreto de Potasio'
n_elemento_quimico = elemento_quimico.replace('Potasio','Magnesio') # REPLACE (antigo_vlr, novo_vlr)
print(elemento_quimico) # valor antigo
print(n_elemento_quimico) # novo valr depois de alterar usando REPLACE

#-------------------------------------------------------------------------------------------------------

frase = '      Omega 3 e bom para a saude'
n_frase = frase.strip()# RETIRA O EXECO DE ESPACOS, LSTRIP espacos a esquerda, RSRIP espacos  a direit
print(frase)
print(n_frase)

#--------------------------------------------------------------------------------------------------------

fruta = 'ABACATE'
print(fruta.center(14))
print(fruta.ljust(10))
print(fruta.rjust(15,'-'))

#-------------------------------------------------------------------------------------------------------

expressao = 'antes só do que malacompanhado'
print(expressao.startswith('an')) # Pergunta se a expressao COMECA com 'an', TRUE or FALSE
print(expressao.endswith('an')) # Pergunta se a expressao TERMINA com 'an', TRUE or FALSE

#-----------------------------------------------------------------------------------------------------------
# DocString
"""
E uma especie de documentacao
que podemos inserir num modulo, funcao
ou classe no Python, entre outros  locais
Respeita deslocamento do texto e é multilinhas
"""
string = """ DOCSTRING armazenada numa variavel tambem """
print(string)





