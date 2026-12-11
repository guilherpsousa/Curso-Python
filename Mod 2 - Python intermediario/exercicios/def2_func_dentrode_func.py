def criar_multiplicador(multiplicador): #1. defini a função criar_multiplicador que recebe um argumento multiplicador
    def multiplicar(numero): #3. defini a função multiplicar que recebe um argumento numero
        return multiplicador*numero
    return multiplicar

duplicar=criar_multiplicador(2) 
#2. chamei a função passando o valor 2 para (multiplicador)

triplicar=criar_multiplicador(3) 

quadruplicar=criar_multiplicador(4) 


print(duplicar(2)) #4. print o resultado da função duplicar passando o valor 2 para (numero)
print(triplicar(2)) #5. print o resultado da função triplicar passando o valor 2 para (numero)
print(quadruplicar(2)) #6. print o resultado da função quadruplicar passando o valor 2 para (numero)