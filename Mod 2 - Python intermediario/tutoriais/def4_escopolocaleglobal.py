"""
Escopo de funções em Python
Escopo significa o local onde aquele código pode atingir.
Existe o escopo global e local.
O escopo global é o escopo onde todo o código é alcançavel.
O escopo local é o escopo onde apenas nomes do mesmo local
    podem ser alcançados.
Não temos acesso a nomes de escopos internos nos escopos externos.
A palavra global faz uma váriavel do escopo externo ser
    a mesma no escopo interno.
"""

x=1

#no def de escopo1, eu chamo x no print, que eu defini no escopo global (fora da def)
    #então sera usado como referência o x do escopo mais próximo (o x do escopo global)

def escopo1():
    y=2
    print("Escopo 1=", x)
    def escopo2():
        print("Escopo 2=", y) #o y definido dentro do escopo1
        def escopo3():
            print("Escopo 3=", x+y)

        escopo3()
    escopo2()
escopo1()

# 1. escopo(1) é chamada no final do código, então a execução começa por ela
# 2. Dentro dela, o Python lê o def escopo2 e só então consegue chamar escopo2()
# 3. Dentro de escopo2, acontece o mesmo, ele lê o def escopo3 e só então chama escopo3()
