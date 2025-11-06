
algo = input('digite algo: ')

print('o tipo primitivo é: ', type(algo))
#respostas booleanas (bom para debuggar?)
print('é um número?', algo.isnumeric())
#ver se é letra
print('é uma letra?', algo.isalpha())
#alphanumerico
print('é uma letra ou número?', algo.isalnum())
#ve se tem apenas espaços. so funciona quando a vasriavel é vazia
print('tem só espaços?', algo.isspace())
#lower
print('é tudo minúsculo?', algo.islower())
#capitalizada
print('está captalizada?', algo.istitle())
#verifica se inicia/termina com uma letra específica
print('começa com A?', algo.startswith('A'))
print('termina com o?', algo.endswith('o'))
print('tira espaços: ', algo.strip())
print('troca as casas maiúsculas e minúsculas: ', algo.swapcase())
print('conta quantos o tem: ', algo.count('o'))
print('troca uma parte da frase por outra coisa: ', algo.replace(algo,"algo"))
print('conta quantas letras tem: ', len(algo))
print('tira o sufixo que termina a string: ', algo.removesuffix(" Python"))
print('deixa a primeira letra em maiúsculo: ', algo.capitalize())
print('deixa tudo em maiúsculo: ',algo.upper())
print('deixa tudo em minúsculo: ', algo.lower())