print("=" * 40)
print("MÉDIA DE TRÊS NOTAS")
print("=" * 40)

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print("-" * 40)
print(f"Nota 1: {nota1}")
print(f"Nota 2: {nota2}")
print(f"Nota 3: {nota3}")
print(f"MÉDIA: {media:.2f}")
print("=" * 40)

if media >= 7:
    print("Aluno APROVADO! ")
elif media >= 5:
    print("Aluno em RECUPERAÇÃO ")
else:
    print("Aluno REPROVADO ")
    