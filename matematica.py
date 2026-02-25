# Funcao BUILTIN
valores = [1,4,7,8,9,32,-1]
print(max(valores))
print(min(valores))
a = -5
b = 4
print(abs(a))# VALOR ABSOLUTO
print(pow(a,b)) # POTENCIALIZACAO -5 elevado 4
c = 2.34657776765
print(round(c,3))# ARRENDONDA OS VALORES round(valor, qtidade_casas)


import math as m

x = 8
y = 100
raiz_quadrada = m.sqrt(x)
print(raiz_quadrada)
print(m.floor(raiz_quadrada))# ARREDONDA PARA BAIXO
print(m.ceil(raiz_quadrada))# ARREDONDA PARA CIMA

logaritimo = m.log10(y)
print(logaritimo)

print(m.pi)
print(m.factorial(y))
