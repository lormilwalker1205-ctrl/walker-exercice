r = float(input("Raio: "))
h = float(input("Altura: "))

base = 3.14 * (r**2)
lateral = 2 * 3.14 * r * h
area = 2 * base + lateral

print("Área:", area)