#busca por palavra em lista
palavras = ['python','programacao','desenvolvinento']
i = 0
while i < len(palavras):
    if palavras[i] == 'python':
        print('Palavra encontrada:')
        break
    i += 1 
else:
    print('Palavra não encontrada:')