"""
args - Argumentos não nomeados
       só pode ser usado dentro de funções (def)
       transforma os valores em tuplas (não podem ser alterados, apenas acessados)
* - *args (empacotamento e desempacotamento)

sum() - função nativa do python que soma todos os valores passados para ela
"""
# Lembre-te de desempacotamento
# x, y, *resto = 1, 2, 3, 4
# print(x, y, resto)

def soma(*args): #1. defini a função soma e empacotei todos os valores com *args
    total=0             #args empacota como tuplas, não posso alterar os valores
    for numero in args:      #se eu não tivesse feito isso, precisaria usar (a, b, c, d, e)
        #print(total, numero)
        total=numero+total
        #print(total)
    return total #3. retornei o valor da variavel total para onde a função foi chamada
                     #usando os argumentos passados para a função

somatotal=soma(1, 2, 3, 4, 5, 6) #2. Chamei a função soma passando todos os argumentos para a 
                                    #função e atribuindo o retorno dela a variavel somatotal

print(f"A soma total é {somatotal}") #5. Imprimi o valor da variavel somatotal

""" FUNÇÃO SUM()
Tudo oque foi feito na função soma, poderia ser feito com a função sum() 
do python, que soma todos os valores passados para ela.
"""
somatotalnovo=sum((1, 2, 3, 4, 5, 6)) #6. Usei a função sum() do python para somar os valores
print(f"A soma total é {somatotalnovo}") #7. Imprimi o valor da variavel somatotal1