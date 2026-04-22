n = int(input("Quantos números? "))

numeros = []

for i in range(n):
    valor = float(input("Digite um número: "))
    numeros.append(valor)

print("Maior:", max(numeros))
print("Menor:", min(numeros))
print("Média:", sum(numeros)/len(numeros))