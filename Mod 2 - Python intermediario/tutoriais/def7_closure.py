"""
Closure e funções que retornam outras funções
"""

def saudacao(msg): #1. definir a função saudacao que recebe um argumento msg 
    def saudar(nome):
        return f'{msg}, {nome}'
    return saudar

bom_dia=saudacao("Bom dia") 
#2. criei uma variavel que passa o argumento "Bom dia" para a...
    # função saudacao

boa_noite=saudacao("Boa noite") #5. criei uma variavel que passa o argumento "Boa noite" para a função saudacao

for i in ['Gui', 'Maria', 'Gu']: #3. criei um loop que vai passar os nomes para a função saudar
    print(bom_dia(i)) #4. chamo a variavel bom_dia, que passa o argumento (i) do loop para a função saudar,                             
    print(boa_noite(i)) #5.1 chamo a variavel boa_noite, que passa o argumento (i) do loop para a função saudar

