"""Exercícios com funções
1. Crie uma função que multiplica todos os argumentos
não nomeados recebidos
Retorne o total para uma variável e mostre o valor
da variável.

"""
def multi(*args):
    total=1
    for numero in args:
        total=total*numero #tambem poderia ter feito total*=numero
    return total

multitotal=multi(1, 5, 10)

print(f'O resultado é {multitotal}')

"""
Crie uma função fala se um número é par ou ímpar.
Retorne se o número é par ou ímpar.
"""

def poui(a):
    if a % 2==0:
        return f"{a} é um número par"
    return f"{a} é um número ímpar"

valor=poui(a=6) #posso fazer assim 
print(valor)

print(poui(a=6)) #ou posso fazer assim, chamando a função direto no print
print(poui(a=5))
print(poui(a=4))