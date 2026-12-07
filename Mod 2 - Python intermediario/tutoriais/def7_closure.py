"""
Closure e funções que retornam outras funções
"""

def saudacao(msg):
    def saudar(nome):
        return f'{msg}, {nome}'
    return saudar

bom_dia=saudacao("Bom dia")
boa_noite=saudacao("Boa noite")

# print(bom_dia('Gui'))  
# print(boa_noite('Maria'))

for i in ['Gui', 'Maria', 'Gu']:
    print(bom_dia(i))
    print(boa_noite(i))