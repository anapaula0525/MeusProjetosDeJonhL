agenda = [('João','123456789','joao@email.com')]
#adicionando um novo contato (tarefa)
agenda.append(('Maria', '987654321','maria@email.com'))
agenda.append(('Carlos', '333444555','carlos@email.com'))
#Listando os contatos usando laço while
i = 0
while i < len(agenda):
    #Desmpacotamento da tupla (nome, telefone, email)
    nome, telefone, email = agenda[i]
    #imprimindo no formato do exemplo
    print(f'{nome} - {telefone} - {email}')
    i += 1