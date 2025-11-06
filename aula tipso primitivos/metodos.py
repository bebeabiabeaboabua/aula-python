



#enumerate(), dá o índice do item da lista e sua posição
frutas = ["maçã", "banana", "uva"]
for i, fruta in enumerate(frutas):
    print(i, fruta)
# 0 maçã
# 1 banana
# 2 uva

#update(), atualiza um dict com novas chaves de uma vez só
dados = {"nome": "Bia"}
dados.update({"idade": 19, "cidade": "Joinville"})
print(dados)  # {'nome': 'Bia', 'idade': 19, 'cidade': 'Joinville'}

#join(), junta itens de uma lista em uma única string com o separador que você quiser
lista = ['Python', 'é', 'massa']
print(' '.join(lista))  # "Python é massa"

#sorted(), organiza itens de uma lista, não altera a lista original
valores = [3, 1, 2]
print(sorted(valores))  # [1, 2, 3]
print(valores)  # [3, 1, 2]

#sum(), soma tudo de uma lista, sem precisar usar for
numeros = [10, 20, 30]
print(sum(numeros))  # 60





