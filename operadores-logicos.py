idade = 25
altura = 1.75

resultado = (idade >= 18) and (altura >= 1.75)
msg = 'Pode participar do eveento ?' + str(resultado)
print(msg)


# Programade disparo de alarme
porta = 'f'
janela = 'a'

alarme = (porta == 'a') or (janela == 'a')
msg = 'Alarme disparado ?'  + str(alarme)
print(msg)

# Operador not

tem_dinheiro = False
tem_dinheiro = not tem_dinheiro # inverte o estado logico
msg = 'Tem dinheiro ?' + str(tem_dinheiro)
print(msg)
