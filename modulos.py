# Importando todos o METODOS E FUNCOES do MODULO MATH
import math
print(math.sqrt(121))

# CRIA UM ALIAS para MODULO, reduz nomes extensos
import math as m
print(m.sqrt(81))

# Importa as FUNCOES e METODOS do MODULO MATH,nao e necessario chamar o modulo
# Cuidado com outra FUNCAO ou METODO que possua o mesmo nome, mas de um MODULO fiferente
from math import sqrt , cos
print(sqrt(9))

