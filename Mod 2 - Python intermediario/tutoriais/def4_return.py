"""
Em Python, return serve para devolver um valor de dentro de uma 
função e encerrar ela na hora.
(ler na ordem de execução, 1, 2, 3, 4)
"""

def dados(): #1. defini o corpo da função.
    a = input('Digite seu nome: ')
    b = int(input('Digite sua idade: '))
    return a, b #3. devolvi os valores de 'a e b' para quem chamou a função.

nome, idade = dados() #2. chamei a função e atribui o retorno dela a duas variáveis.

#4. depois de chamar a função, usei os valores retornados para printar.
print(f'Seu nome é {nome} e sua idade é {idade}.')

#_#_# #_#_# #_#_# #_#_# #_#_# #_#_# #_#_# #_#_# #_#_# #_#_# #_#_# #_#_#

def idade(a): #1. defino a função idade com parâmetro (a)
    if a>20: #3. se o parâmetro a for maior que 20 executa a linha de baixo
        return print("voce é velho")
    print("voce é novo") #4. se não for maior que 20, executa esse print

(idade(10)) #2. chamo a função idade e passo o valor 10 como parâmetro