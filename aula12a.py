nome = str(input('Qual é o seu nome? '))
if nome == 'Pedro':
    print('Que nome bonito você tem!')
elif nome == 'Davi' or nome == 'Matheus' or nome == 'Gabriela':
    print('Seu nome é popular.')
else:
    print('Seu nome é feio!')
print('Tenha um bom dia, {}!'.format(nome))
