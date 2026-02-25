# Manipulacao de arquivos
# Modo "r"  -> Read (leitura): abre o arquivo para leitura. Erro se não existir.
# Modo "w"  -> Write (escrita): cria ou sobrescreve o arquivo. Apaga conteúdo anterior.
# Modo "a"  -> Append (acréscimo): abre para adicionar conteúdo ao final. Mantém o existente.
# Modo "x"  -> Create (criação exclusiva): cria novo arquivo. Erro se já existir.
# Modo "r+" -> Read + Write: leitura e escrita no mesmo arquivo.
# Modo "w+" -> Write + Read: cria/sobrescreve e permite leitura.
# Modo "a+" -> Append + Read: adiciona ao final e permite leitura.

manipulador = open('arquivo.txt','r')
print(f'usando o metodo  read():\n')
