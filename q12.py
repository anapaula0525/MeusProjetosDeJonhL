estoque=[('produto 1', 10), ('produto2',5)]
#adicionando um novo produto(tarefa)
estoque.append(('produto3',7))
estoque.append(('teclado',25))
#imprimindo a lista atualizada usando um laço while
i = 0
while i < len(estoque):
    #Desempacotamento da tupla (produto, quantidade)
    produto, quantidade = estoque[i]
    #Usando o formato de impressão solicitado no exemplo
    print(f'Produto: {produto}, Quantidade: {quantidade}')
    i+=1


