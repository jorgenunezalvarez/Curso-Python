lista = [2,4,6,7,8,99,1]
palavra = 'Bosnia'
for item in lista:
    print(item)

for letra in palavra:
    print(letra)
# RANGE (valor_inicial , valor_final , incremento)
for numero in range(1,20):
    print(numero)

for numero in range(1,20,5):
    print(numero)


nome = input('Digite seu nome: ')
for x in range(10):
    print(f'{x+1} {nome}')

pedras = ('Rubi','Esmeralda','Turmalina','Quartzo','Diamante')

for pedra in pedras:
    if pedra == 'Quartzo' :  # PULA O QUARTZO E CONTINUA NO LACO
        continue
    print(pedra)