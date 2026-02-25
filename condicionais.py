# simples, composto, encadeado
n1 = n2  = 0.0
media = 0.0

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))

# calcular a media aritmetica da nota

media = (n1 + n2)/2
if (media >= 7):
    print("Resultado : Aprovado !") 
    print("Parabens")
elif (media >=5):
    print("Voce esta de recuperacao")
else :
    print("Aluno Reprovado")

print('Sua media e {} '.format(media))

