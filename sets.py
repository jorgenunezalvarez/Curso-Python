planeta_anao = {'Plutao',  'Ceres', 'Eris', 'Almea'}
print(len(planeta_anao)) # conta quantos planetas sao

for astro in planeta_anao:
    print(astro.upper(), end='') # TODO NO MESMA LINHA

astros = ['Lua','Venus','Sirius','Marte','Lua']
print(astros, end='')
astro_set = set(astros)  # GEROU UM CONJUTO, NA MATEMATICA O CONJUNTO NAO TEM REPETICAO DE ELEMENTOS
print(astro_set) # A LUA SO APARECE UMA VEZ

astros1 = {'Lua','Venus','Sirius','Marte'}
astros2 = {'Lua','Venus','Sirius','Marte','Urano'}
print(astros1 == astros2)
print(astros1 | astros2) # uniao de conjuntos
print(astros1.union(astros2)) # uniao de conjuntos
print(astros1 & astros2) #intersecao de conjuntos
print(astros1.intersection(astros2))# interseccaao de conjuntos
print(astros1 ^ astros2) # diferenca entre conjuntos

astros1.add('Sol')# acresenta um novo elemento
astros1.pop()# ele retira um elemento aleatorio
print(astros1)



