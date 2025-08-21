Lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Resultado = int(input("Digite un número: "))

for i in Lista:
    if i == Resultado:
        print("Número encontrado:", i)
        break
