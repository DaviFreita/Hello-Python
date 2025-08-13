frutas = ["maça", "banana", "pera", "laranja"]
carne = "picanha"

'''Vai ler cada nome que está na lista, separadamente'''
for lista in frutas:
    print(lista)

'''Vai ler caracter por caracter'''
for letra in carne:
    print(letra)

'''Vai mostrar numero de 0 a 4 range(cinco numeros)'''
for num in range(5):
    print(num)

'''quadrados ira atribuir os numeros ao quadrado de 1, 6
usado o for com range para ter um loop e descobrir o resultado'''
quadrados = [x**2 for x in range(1, 6)]
print(quadrados)


