#Rastreamento de Produtos Comprados (Tupla)

compras = [('produto1', 7, 20), ('produto2', 8, 40)]
total = 0
i = 0
while i < len(compras):
 produto, quantidade, preco = compras[i]
 total += quantidade * preco
 i += 1
print(f'Total da compra: {total}')