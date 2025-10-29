import random
import time

def digitarnumero(): #função que pede o numero e valida o que foi digitado
    while True:
        entrada = input('Seu palpite 👉 ').strip()
        try:
            palpite = int(entrada)
            return palpite #faz a função retornar esse valor!
        except ValueError:
            if entrada == '':
                print('digite alguma coisa!!')
            else:
                print('Digite apenas números (inteiros)!')
            # nao vai sair até a pessoa digitar certo
numero = 1
#numero = random.randint(1,50)
jogar = 's'
print('Bem-vindo ao jogo da adivinhação!\n')

while jogar == 's':
    print('Tente adivinhar o número entre 1 e 50!')
    tentativas = 1
    palpite = digitarnumero()
    while palpite != numero:
        if palpite < numero:
            print('Baixo! Tente um número maior.')
        elif palpite > numero:
            print('Alto! Tente um número menor.')
        palpite = digitarnumero()
        tentativas = tentativas + 1
            
    if tentativas == 1:
        print('Nossa!!! Arrasou muito! Acertou de primeira')
    elif tentativas < 5:
        print(f'Caramba, divou. Acertou muito rápido! Com só {tentativas} tentativas')
    else:
        print(f'acertou com {tentativas} tentativas')
    while True:
        jogar = input('Quer jogar de novo? (s/n): ').lower()
        if jogar in ['s', 'n']:
            break
        else:
            print('Digite s ou n')
    
print('Obrigada por jogar!')
        