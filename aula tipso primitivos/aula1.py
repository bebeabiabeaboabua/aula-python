#int - inteiro
#float - decimais "4.5"
#bool - True or False
#str - caracteres, palavras, frases 'oiiii'

n = input('diggite: ')
#print(type(n))

#respostas booleanas (bom para debuggar?)
print(n.isnumeric())

#ver se é letra
print(n.isalpha())

#alphanumerico
print(n.isalnum())

#ve se tem apenas espaços. so funciona quando a vasriavel é vazia
print(n.isspace())

#lower
print(n.islower())

#capitalizada
print(n.istitle())

#verifica se inicia/termina com uma letra específica
print(n.startswith('o'))
print(n.endswith('o'))
