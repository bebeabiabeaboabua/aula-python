


import random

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
jogar = 's' #define jogar como 's' pra entrar no loop
print('Bem-vindo ao jogo da adivinhação!\n')

while jogar == 's': #entra no loop principal do jogo
    numero = random.randint(1,50)
    print('Tente adivinhar o número entre 1 e 50!')
    tentativas = 1
    palpite = digitarnumero() #o valor que a função retornar vai ser o palpite, esse fica fora do loop, pq ele precisa de pelo menos um valor de palpite pra poder entrar
    while palpite != numero: #enquanto o palpite for diferente do número gerado, fica no loop
        if palpite < numero: #comparações pra saber se a pessoa precisa chutar mais alto ou mais baixo
            print('Baixo! Tente um número maior.')
        elif palpite > numero:
            print('Alto! Tente um número menor.')
        palpite = digitarnumero() #depois de avisar, pede um novo palpite
        tentativas = tentativas + 1 # soma mais uma tentativa
            
    if tentativas == 1: #mensagem personalizada quando acerta dependendo do número de tentativas
        print('Nossa!!! Arrasou muito! Acertou de primeira')
    elif tentativas < 5:
        print(f'Caramba, divou. Acertou muito rápido! Com só {tentativas} tentativas')
    else:
        print(f'acertou com {tentativas} tentativas')
    while True: #loop que continua enquanto a pessoa não digitar algo válido
        jogar = input('Quer jogar de novo? (s/n): ').strip().lower() #pede pra digitar s ou n, corta espaço e deixa tudo minusculo
        if jogar in ['s', 'n']:
            break #sai do loop, se a pessoa digitou sim entra no loop principal de novo, caso contrário sai
        else:
            print('Digite s ou n')
    
print('Obrigada por jogar!') #mensagem caso a pessoa escolha não jogar de novo
        
        
        